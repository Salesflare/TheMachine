// Only SDK calls and callback lifetimes live here. The recording thread handles timing and files.
#import <AVFoundation/AVFoundation.h>
#import <CoreAudio/CoreAudio.h>
#import <CoreAudio/HostTime.h>
#import <CoreAudio/AudioHardwareTapping.h>
#import <CoreAudio/CATapDescription.h>
#import <mach/mach_time.h>
#include <unistd.h>
#include <stdbool.h>
#include <stdio.h>

typedef void (*Samples)(void *, const float *, uint32_t, uint32_t, double, uint64_t);
typedef void (*Permission)(void *, bool);
static const AudioObjectID systemObject = kAudioObjectSystemObject;

static AudioObjectPropertyAddress address(AudioObjectPropertySelector selector) {
    return (AudioObjectPropertyAddress){selector, kAudioObjectPropertyScopeGlobal, kAudioObjectPropertyElementMain};
}

static bool property(AudioObjectID id, AudioObjectPropertySelector selector, void *out, UInt32 size) {
    AudioObjectPropertyAddress a = address(selector);
    UInt32 got = size;
    return AudioObjectGetPropertyData(id, &a, 0, NULL, &got, out) == noErr && got == size;
}

void machine_mac_mic_permission(void *ctx, Permission reply) {
    [AVCaptureDevice requestAccessForMediaType:AVMediaTypeAudio
                            completionHandler:^(BOOL allowed) { reply(ctx, allowed); }];
}

bool machine_mac_mic_allowed(void) {
    return [AVCaptureDevice authorizationStatusForMediaType:AVMediaTypeAudio] == AVAuthorizationStatusAuthorized;
}

uint64_t machine_mac_clock(bool continuous) {
    return AudioConvertHostTimeToNanos(continuous ? mach_continuous_time() : AudioGetCurrentHostTime());
}

AudioObjectID machine_mac_default(bool input, Float64 *rate) {
    AudioObjectID id = kAudioObjectUnknown;
    *rate = 0;
    property(systemObject, input ? kAudioHardwarePropertyDefaultInputDevice : kAudioHardwarePropertyDefaultOutputDevice,
             &id, sizeof(id));
    if (id) property(id, kAudioDevicePropertyNominalSampleRate, rate, sizeof(*rate));
    return id;
}

// Use a retained Objective-C block as the opaque stream. It closes the audio source before releasing the callback context.
static void *stream(void (^close)(void)) {
    return (__bridge_retained void *)[close copy];
}

void machine_mac_close(void *handle) {
    @autoreleasepool {
        void (^close)(void) = (__bridge_transfer void (^)(void))handle;
        close();
    }
}

// The native callback can briefly outlive stop/removeTap. Its block retains this token until the last invocation returns.
// Rust owns one reference separately; capture never dereferences a context that has already been freed.
typedef void (*Release)(void *);
@interface MachineSamples : NSObject
@property void *context;
@property Release releaseContext;
@property Samples samples;
@end
@implementation MachineSamples
- (void)dealloc { if (_releaseContext) _releaseContext(_context); }
@end

void *machine_mac_mic(void *ctx, Release release, Samples samples) {
    @autoreleasepool {
        MachineSamples *sink = [MachineSamples new];
        sink.context = ctx; sink.releaseContext = release; sink.samples = samples;
        // A route can disappear at any step here, and AVAudioEngine then throws. It must not reach Rust.
        @try {
            AVAudioEngine *engine = [AVAudioEngine new];
            AVAudioInputNode *input = engine.inputNode;
            AVAudioFormat *format = [input outputFormatForBus:0];
            if (format.sampleRate <= 0 || format.channelCount == 0 || format.commonFormat != AVAudioPCMFormatFloat32) return NULL;
            [input installTapOnBus:0 bufferSize:1024 format:nil block:^(AVAudioPCMBuffer *buffer, AVAudioTime *time) {
                const float *const *channels = buffer.floatChannelData;
                if (channels && channels[0] && time.isHostTimeValid) {
                    sink.samples(sink.context, channels[0], buffer.frameLength, (uint32_t)buffer.stride,
                                 buffer.format.sampleRate, AudioConvertHostTimeToNanos(time.hostTime));
                }
            }];
            [engine prepare];
            if (![engine startAndReturnError:NULL]) {
                [input removeTapOnBus:0];
                return NULL;
            }
            return stream(^{ [engine stop]; [input removeTapOnBus:0]; });
        } @catch (NSException *exception) {
            return NULL;
        }
    }
}

bool machine_mac_can_tap(void) {
    if (@available(macOS 14.4, *)) return true;
    return false;
}

static void report(bool probe, const char *call, OSStatus status, const char *success, bool privacy) {
    if (probe) fprintf(stderr, "%s: %s (OSStatus %d)\n", call,
        status == noErr ? success : privacy && status == kAudioDevicePermissionsError ? "denied by privacy" : "failed", (int)status);
}

void *machine_mac_playback(void *ctx, Release release, Samples samples, bool *denied, AudioObjectID *aggregate, bool probe) {
    *denied = false;
    @autoreleasepool {
        MachineSamples *sink = [MachineSamples new];
        sink.context = ctx; sink.releaseContext = release; sink.samples = samples;
        if (@available(macOS 14.4, *)) {
            AudioObjectID own = kAudioObjectUnknown;
            AudioObjectPropertyAddress pidAddress = address(kAudioHardwarePropertyTranslatePIDToProcessObject);
            pid_t pid = getpid();
            UInt32 size = sizeof(own);
            AudioObjectGetPropertyData(systemObject, &pidAddress, sizeof(pid), &pid, &size, &own);
            CATapDescription *description = [[CATapDescription alloc] initMonoGlobalTapButExcludeProcesses:own ? @[@(own)] : @[]];
            description.privateTap = YES;
            description.muteBehavior = CATapUnmuted;
            AudioObjectID tap = kAudioObjectUnknown, device = kAudioObjectUnknown;
            AudioDeviceIOProcID io = NULL;
            OSStatus status = AudioHardwareCreateProcessTap(description, &tap);
            report(probe, "AudioHardwareCreateProcessTap", status, "created", false);
            if (status == noErr) {
                AudioStreamBasicDescription format = {0};
                if (property(tap, kAudioTapPropertyFormat, &format, sizeof(format)) &&
                    format.mFormatID == kAudioFormatLinearPCM && (format.mFormatFlags & kAudioFormatFlagIsFloat) &&
                    format.mChannelsPerFrame == 1 && format.mBytesPerFrame == sizeof(float) && format.mSampleRate > 0) {
                    NSDictionary *spec = @{
                        @kAudioAggregateDeviceNameKey: @"The Machine audio",
                        @kAudioAggregateDeviceUIDKey: [NSUUID UUID].UUIDString,
                        @kAudioAggregateDeviceIsPrivateKey: @YES,
                        // Don't wait for a process to play sound inside AudioDeviceStart.
                        @kAudioAggregateDeviceTapAutoStartKey: @NO,
                        @kAudioAggregateDeviceTapListKey: @[@{
                            @kAudioSubTapUIDKey: description.UUID.UUIDString,
                            @kAudioSubTapDriftCompensationKey: @YES
                        }]
                    };
                    status = AudioHardwareCreateAggregateDevice((__bridge CFDictionaryRef)spec, &device);
                    report(probe, "AudioHardwareCreateAggregateDevice (private)", status, "created", false);
                    if (status == noErr) {
                        status = AudioDeviceCreateIOProcIDWithBlock(&io, device, NULL,
                            ^(const AudioTimeStamp *now, const AudioBufferList *input, const AudioTimeStamp *time,
                              AudioBufferList *output, const AudioTimeStamp *outTime) {
                            if (!input || !time || input->mNumberBuffers != 1 || !(time->mFlags & kAudioTimeStampHostTimeValid)) return;
                            const AudioBuffer *buffer = &input->mBuffers[0];
                            if (buffer->mData && buffer->mNumberChannels == 1) {
                                sink.samples(sink.context, buffer->mData, buffer->mDataByteSize / sizeof(float), 1,
                                             format.mSampleRate, AudioConvertHostTimeToNanos(time->mHostTime));
                            }
                        });
                        report(probe, "AudioDeviceCreateIOProcIDWithBlock", status, "created", true);
                        if (status == noErr) {
                            status = AudioDeviceStart(device, io); // macOS requests sound permission here
                            report(probe, "AudioDeviceStart", status, "started", true);
                            if (status == noErr) {
                                *aggregate = device;
                                return stream(^{
                                    AudioDeviceStop(device, io);
                                    AudioDeviceDestroyIOProcID(device, io);
                                    AudioHardwareDestroyAggregateDevice(device);
                                    AudioHardwareDestroyProcessTap(tap);
                                });
                            }
                        }
                    }
                }
            }
            if (io) AudioDeviceDestroyIOProcID(device, io);
            if (device) AudioHardwareDestroyAggregateDevice(device);
            if (tap) AudioHardwareDestroyProcessTap(tap);
            *denied = status == kAudioDevicePermissionsError;
        }
        return NULL;
    }
}

bool machine_mac_playback_alive(AudioObjectID device) {
    UInt32 alive = 0, running = 0;
    return property(device, kAudioDevicePropertyDeviceIsAlive, &alive, sizeof(alive)) && alive != 0 &&
        (!property(device, kAudioDevicePropertyDeviceIsRunning, &running, sizeof(running)) || running != 0);
}

// No process identity leaves this call. An incomplete view (including a sandbox that cannot see its own
// active input, while `recording` the microphone) must not be mistaken for evidence that the call ended.
int machine_mac_other_inputs(bool recording) {
    if (@available(macOS 14.4, *)) {
        AudioObjectPropertyAddress list = address(kAudioHardwarePropertyProcessObjectList);
        AudioObjectID ids[1024];
        UInt32 size = 0;
        if (AudioObjectGetPropertyDataSize(systemObject, &list, 0, NULL, &size) != noErr ||
            size > sizeof(ids) || size % sizeof(ids[0]) != 0 ||
            AudioObjectGetPropertyData(systemObject, &list, 0, NULL, &size, ids) != noErr ||
            size > sizeof(ids) || size % sizeof(ids[0]) != 0) return -1;
        bool own = false, unknown = false;
        for (UInt32 i = 0; i < size / sizeof(ids[0]); i++) {
            UInt32 running = 0;
            pid_t pid = 0;
            if (!property(ids[i], kAudioProcessPropertyIsRunningInput, &running, sizeof(running))) {
                unknown = true;
            } else if (running) {
                if (!property(ids[i], kAudioProcessPropertyPID, &pid, sizeof(pid)) || pid <= 0) unknown = true;
                else if (pid == getpid()) own = true;
                else return 1;
            }
        }
        return (own || !recording) && !unknown ? 0 : -1;
    }
    return -1;
}
