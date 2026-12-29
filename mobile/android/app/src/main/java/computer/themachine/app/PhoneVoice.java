package computer.themachine.app;

import android.content.Context;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Set;

/**
 * A text said by the phone's own voice, for the Machine's page (www/inject.js, machinePhone.say: the morning story's Listen), as Android's
 * WebView has no speech of its own. Only a voice that works on the phone itself: one that needs the network would send the text out.
 * Everything runs on the main thread.
 */
final class PhoneVoice {

    interface Done {
        void state(String state);
    }

    private final Context context;
    private final Runner main;
    private TextToSpeech speech;
    private int ready = TextToSpeech.STOPPED; // until the engine says SUCCESS or ERROR
    private final List<Runnable> waiting = new ArrayList<>();
    private Done saying;
    private int count;

    interface Runner {
        void run(Runnable work);
    }

    PhoneVoice(Context context, Runner main) {
        this.context = context;
        this.main = main;
    }

    /** "on" when there is a voice for this language on the phone, else "off". */
    void can(String lang, Done done) {
        started(() -> done.state(voice(lang) == null ? "off" : "on"));
    }

    /** "ok" once it is said or stopped, "off" when it can't be. */
    void say(String text, String lang, Done done) {
        started(() -> {
            stop();
            Voice voice = voice(lang);
            if (voice == null || speech.setVoice(voice) != TextToSpeech.SUCCESS || text.length() > TextToSpeech.getMaxSpeechInputLength()) {
                done.state("off");
                return;
            }
            saying = done;
            if (speech.speak(text, TextToSpeech.QUEUE_FLUSH, null, String.valueOf(++count)) != TextToSpeech.SUCCESS) ended("off");
        });
    }

    void stop() {
        if (saying == null) return;
        count++; // what the engine still says about the one before is late
        speech.stop();
        ended("ok");
    }

    void close() {
        stop();
        if (speech != null) speech.shutdown();
        speech = null;
        ready = TextToSpeech.STOPPED;
    }

    private void started(Runnable work) {
        if (speech != null && ready != TextToSpeech.STOPPED) {
            work.run();
            return;
        }
        waiting.add(work);
        if (speech != null) return;
        speech = new TextToSpeech(context, status -> main.run(() -> {
            if (speech == null) return;
            ready = status;
            List<Runnable> now = new ArrayList<>(waiting);
            waiting.clear();
            for (Runnable w : now) w.run();
        }));
        speech.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            @Override
            public void onStart(String id) {}

            @Override
            public void onDone(String id) {
                over(id, "ok");
            }

            @Override
            public void onError(String id) {
                over(id, "off");
            }
        });
    }

    private void over(String id, String state) {
        main.run(() -> {
            if (id.equals(String.valueOf(count))) ended(state);
        });
    }

    private void ended(String state) {
        Done done = saying;
        saying = null;
        if (done != null) done.state(state);
    }

    private Voice voice(String lang) {
        if (ready != TextToSpeech.SUCCESS) return null;
        String want = Locale.forLanguageTag(lang).getLanguage();
        Voice usual = speech.getDefaultVoice(), found = null;
        if (fits(usual, want)) return usual;
        Set<Voice> voices = speech.getVoices();
        if (voices == null) return null;
        for (Voice v : voices) {
            if (!fits(v, want)) continue;
            boolean here = v.getLocale().getCountry().equals(Locale.getDefault().getCountry());
            boolean there = found != null && found.getLocale().getCountry().equals(Locale.getDefault().getCountry());
            if (found == null || (here && !there) || (here == there && v.getQuality() > found.getQuality())) found = v;
        }
        return found;
    }

    private static boolean fits(Voice v, String want) {
        // the engine gives a language as two letters or three (nld)
        return v != null && !v.isNetworkConnectionRequired() && !v.getFeatures().contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED)
            && (v.getLocale().getLanguage().equals(want) || iso3(v.getLocale()).equals(iso3(new Locale(want))));
    }

    private static String iso3(Locale l) {
        try {
            return l.getISO3Language();
        } catch (java.util.MissingResourceException e) {
            return l.getLanguage();
        }
    }
}
