package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNull;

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
    public void itsFrontPageOrAnyOtherPartOpensTheAppAsItIs() {
        assertEquals("", AppLink.place(SAVED, SAVED));
        assertEquals("", AppLink.place(SAVED + "#", SAVED));
        assertEquals("", AppLink.place(SAVED + "#settings/general", SAVED));
        assertEquals("", AppLink.place(SAVED + "#card=" + ID + "&x=1", SAVED));
        assertEquals("", AppLink.place(SAVED + "#card=" + ID.toUpperCase(), SAVED));
        assertEquals("", AppLink.place(SAVED + "#chat=\"x", SAVED));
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
}
