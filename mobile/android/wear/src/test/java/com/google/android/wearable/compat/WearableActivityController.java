package com.google.android.wearable.compat;

import android.app.Activity;
import android.os.Bundle;

/** A watch has this class in its system (always-on screens); the tests don't, and need it to open the app. It does nothing. */
public class WearableActivityController {
    public WearableActivityController(String tag, Activity activity, AmbientCallback callback) {}

    public void onCreate() {}

    public void onResume() {}

    public void onPause() {}

    public void onStop() {}

    public void onDestroy() {}

    public void setAmbientEnabled() {}

    public void setAutoResumeEnabled(boolean enabled) {}

    public void setAmbientOffloadEnabled(boolean enabled) {}

    public boolean isAmbient() {
        return false;
    }

    public abstract static class AmbientCallback {
        public void onEnterAmbient(Bundle details) {}

        public void onUpdateAmbient() {}

        public void onExitAmbient() {}

        public void onInvalidateAmbientOffload() {}
    }
}
