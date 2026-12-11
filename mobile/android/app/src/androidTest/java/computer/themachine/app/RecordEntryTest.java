package computer.themachine.app;

import android.content.Context;
import android.content.SharedPreferences;
import android.webkit.WebView;
import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;
import org.junit.Test;
import org.junit.runner.RunWith;

import static androidx.test.espresso.Espresso.onView;
import static androidx.test.espresso.assertion.ViewAssertions.matches;
import static androidx.test.espresso.matcher.ViewMatchers.isDisplayed;
import static androidx.test.espresso.matcher.ViewMatchers.withText;
import static org.junit.Assert.assertEquals;

@RunWith(AndroidJUnit4.class)
public class RecordEntryTest {
    private static final String DASHBOARD = "https://machine.example/dashboard/";

    @Test
    public void onlyTheDashboardOpensTheRecorderAndItWaitsForConsent() throws Exception {
        Context app = InstrumentationRegistry.getInstrumentation().getTargetContext();
        SharedPreferences prefs = app.getSharedPreferences("machine_shell", Context.MODE_PRIVATE);
        String previous = prefs.getString("machine", null);
        prefs.edit().putString("machine", DASHBOARD).commit();
        try (ActivityScenario<MainActivity> scenario = ActivityScenario.launch(MainActivity.class)) {
            load(scenario, DASHBOARD + "_machine/login");
            script(scenario, "MachinePhone.onmessage = e => window.recordResult = JSON.parse(e.data).state;"
                + "MachinePhone.postMessage(JSON.stringify({ask:'recordMeeting', id:'test'}))");
            await(scenario, "window.recordResult === 'off'");

            load(scenario, DASHBOARD + "#calendar");
            await(scenario, "typeof window.machinePhone?.recordMeeting === 'function'");
            script(scenario, "window.machinePhone.recordMeeting();");
            onView(withText(R.string.record_consent)).check(matches(isDisplayed()));
            onView(withText(R.string.record_start)).check(matches(isDisplayed()));
        } finally {
            prefs.edit().putString("machine", previous).commit();
        }
    }

    private static void load(ActivityScenario<MainActivity> scenario, String url) throws Exception {
        scenario.onActivity(a -> a.getBridge().getWebView().loadDataWithBaseURL(
            url, "<!doctype html><title>Recording fixture</title>", "text/html", "UTF-8", url));
        await(scenario, "document.title === 'Recording fixture' && location.href === '" + url
            + "' && typeof window.MachinePhone?.postMessage === 'function'");
    }

    private static String script(ActivityScenario<MainActivity> scenario, String code) throws Exception {
        CompletableFuture<String> result = new CompletableFuture<>();
        scenario.onActivity(a -> {
            WebView web = a.getBridge().getWebView();
            web.evaluateJavascript(code, result::complete);
        });
        return result.get(5, TimeUnit.SECONDS);
    }

    private static void await(ActivityScenario<MainActivity> scenario, String predicate) throws Exception {
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10);
        String value;
        do {
            value = script(scenario, predicate);
            if ("true".equals(value)) return;
        } while (System.nanoTime() < deadline);
        assertEquals(predicate, "true", value);
    }
}
