package computer.themachine.app;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import org.junit.Test;

/** Messenger and Instagram chats from their notifications (PhoneChats). All names and words are made up. */
public class PhoneChatsTest {

    private static final String ITEM = "{\"key\":\"k\",\"package\":\"com.facebook.orca\"}";

    private static PhoneChats.Message theirs(String text, long at) {
        return new PhoneChats.Message(text, at, "Sam Lee", "user:77", false);
    }

    @Test
    public void onlyTheTwoAppsComeAsChats() {
        assertTrue(PhoneChats.app("com.facebook.orca"));
        assertTrue(PhoneChats.app("com.instagram.android"));
        assertFalse(PhoneChats.app("com.whatsapp"));
        assertFalse(PhoneChats.app(null));
    }

    @Test
    public void aChatGoesWithItsMessagesAndTheOwnersOwnHaveNoSender() {
        String line = PhoneChats.with(ITEM, "t_1", "Sam Lee", false, true,
            Arrays.asList(theirs("Lunch \"soon\"?", 5L), theirs(" ", 6L), new PhoneChats.Message("Noon", 7L, "", null, true)));
        assertEquals("{\"key\":\"k\",\"package\":\"com.facebook.orca\",\"chat\":{\"id\":\"t_1\",\"name\":\"Sam Lee\",\"group\":false,\"can_reply\":true,"
            + "\"messages\":[{\"at_ms\":5,\"text\":\"Lunch \\\"soon\\\"?\",\"mine\":false,\"sender\":\"Sam Lee\",\"sender_key\":\"user:77\"},"
            + "{\"at_ms\":7,\"text\":\"Noon\",\"mine\":true}]}}", line);
        assertEquals(ITEM, PhoneChats.with(ITEM, null, "Sam Lee", false, true, Collections.<PhoneChats.Message>emptyList()));
        assertEquals(ITEM, PhoneChats.with(ITEM, null, "Sam Lee", false, true, Arrays.asList(theirs("", 5L))));
    }

    @Test
    public void aLongChatKeepsItsNewestMessages() {
        List<PhoneChats.Message> many = new ArrayList<>();
        for (int i = 0; i < 60; i++) many.add(theirs("m" + i + ".", i + 1));
        String line = PhoneChats.with(ITEM, null, "Sam Lee", false, false, many);
        assertFalse(line.contains("\"m9.\""));
        assertTrue(line.contains("\"m10.\""));
        assertTrue(line.contains("\"m59.\""));
        StringBuilder big = new StringBuilder();
        for (int i = 0; i < 3000; i++) big.append('x');
        many.clear();
        for (int i = 0; i < 50; i++) many.add(theirs(big.toString(), i + 1));
        assertTrue(PhoneChats.with(ITEM, null, "Sam Lee", false, false, many).length() < 30_000);
    }

    @Test
    public void theChatsIdIsTheMachines() { // tests/test_phone_threads.py has the same two
        assertEquals("pn:46420d35782728e047c7482d6a5b5a84", PhoneChats.chatId("com.facebook.orca", "ph_0123456789abcdef", "0|k", "t_1", "Sam Lee"));
        assertEquals("pn:9c53cc5ad0cadbcced5918642d3201ba", PhoneChats.chatId("com.facebook.orca", "ph_0123456789abcdef", "0|k", null, "Zoë 🙂"));
    }

    @Test
    public void oneNotificationForTwoPeopleIsNeverTheSameChat() {
        assertFalse(PhoneChats.chatId("com.instagram.android", "ph_1", "k", null, "Sam Lee").equals(PhoneChats.chatId("com.instagram.android", "ph_1", "k", null, "Ana Diaz")));
    }

    @Test
    public void aReplyIsAcceptedOnlyOnceAndroidDeliveredIt() {
        assertEquals(PhoneChats.Outcome.GONE, PhoneChats.outcome(false, true, false, true));
        assertEquals(PhoneChats.Outcome.NO_REPLY, PhoneChats.outcome(true, false, false, false));
        assertEquals(PhoneChats.Outcome.REFUSED, PhoneChats.outcome(true, true, true, false));
        assertEquals(PhoneChats.Outcome.UNKNOWN, PhoneChats.outcome(true, true, false, false));
        assertEquals(PhoneChats.Outcome.ACCEPTED, PhoneChats.outcome(true, true, false, true));
    }

    @Test
    public void anUploadSaysWhetherRepliesAreOnAndWhatCameOfThem() {
        assertEquals("{\"notifications\":[],\"replies\":\"off\"}", PhoneChats.said("{\"notifications\":[]}", false, Collections.<String>emptyList()));
        assertEquals("{\"notifications\":[],\"replies\":\"on\",\"replied\":[{\"id\":\"j1\",\"outcome\":\"no_reply\"}]}",
            PhoneChats.said("{\"notifications\":[]}", true, Arrays.asList(PhoneChats.outcomeOf("j1", PhoneChats.Outcome.NO_REPLY))));
    }
}
