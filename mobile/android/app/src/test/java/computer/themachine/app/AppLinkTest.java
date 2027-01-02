package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNull;

import java.util.Arrays;
import java.util.Collections;

import org.junit.Test;

/** A hosted Machine's link the phone hands to the app (AppLink). All names and ids are made up. */
public class AppLinkTest {

    private static final String SAVED = "https://sam.app.themachine.computer/";
    private static final String ID = "0123456789abcdef";

    @Test
    public void theSavedMachinesToDoOpensAtItsCardOrChat() {
        assertEquals("card=" + ID, AppLink.place(SAVED + "#card=" + ID, SAVED));
        assertEquals("chat=" + ID, AppLink.place(SAVED + "#chat=" + ID, SAVED));
    }

    @Test
    public void itsBareFrontPageOpensTheAppAsItIs() {
        assertEquals("", AppLink.place(SAVED, SAVED));
        assertEquals("", AppLink.place(SAVED + "#", SAVED));
    }

    @Test
    public void anotherPartOfItsDashboardGoesToTheBrowserAsItIs() {
        assertNull(AppLink.place(SAVED + "#settings/hours", SAVED));
        assertNull(AppLink.place(SAVED + "#card=" + ID + "&x=1", SAVED));
        assertNull(AppLink.place(SAVED + "#card=" + ID.toUpperCase(), SAVED));
        assertNull(AppLink.place(SAVED + "#chat=\"x", SAVED));
    }

    @Test
    public void anotherMachineAnotherPageOrNoMachineSavedGoesToTheBrowser() {
        assertNull(AppLink.place("https://ann.app.themachine.computer/#card=" + ID, SAVED));
        assertNull(AppLink.place("https://sam.app.themachine.computer.example.org/#card=" + ID, SAVED));
        assertNull(AppLink.place(SAVED + "?compact=1#card=" + ID, SAVED));
        assertNull(AppLink.place(SAVED + "x#card=" + ID, SAVED));
        assertNull(AppLink.place(SAVED + "#card=" + ID, null));
        assertNull(AppLink.place(null, SAVED));
    }

    @Test
    public void aLinkForTheBrowserLandsInTheDefaultBrowserNeverInTheApp() {
        String own = "computer.themachine.app";
        assertEquals("org.mozilla.firefox", AppLink.browser("org.mozilla.firefox", Arrays.asList("com.android.chrome", "org.mozilla.firefox"), own));
        // no default picked (the system's chooser) or the app itself: the first other browser
        assertEquals("com.android.chrome", AppLink.browser("android", Arrays.asList(own, "com.android.chrome"), own));
        assertEquals("com.android.chrome", AppLink.browser(own, Arrays.asList(own, "com.android.chrome"), own));
        assertEquals("com.android.chrome", AppLink.browser(null, Arrays.asList("com.android.chrome"), own));
        // only the app, or nothing: nowhere, rather than back into the app
        assertNull(AppLink.browser(own, Arrays.asList(own, "android"), own));
        assertNull(AppLink.browser(null, Collections.emptyList(), own));
    }

    @Test
    public void continueOnPhoneOpensOnlyAToDosChat() {
        assertEquals("chat=" + ID, AppLink.chat(ID, false));
        assertEquals("signin-for=" + ID, AppLink.chat(ID, true));
        assertNull(AppLink.chat(null, true));
        assertNull(AppLink.chat(ID + "&x=1", true));
        assertNull(AppLink.chat("settings", false));
    }

    @Test
    public void theWidgetOpensOnlyChatAndToDos() {
        assertEquals("chat", AppLink.tab("chat"));
        assertEquals("todos", AppLink.tab("todos"));
        assertNull(AppLink.tab("settings/hours"));
        assertNull(AppLink.tab(null));
    }
}
