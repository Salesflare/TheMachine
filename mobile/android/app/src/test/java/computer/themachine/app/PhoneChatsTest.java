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
    public void aQueuedLineLosesItsMessagesOnceChatsAreOff() {
        String line = PhoneChats.with(ITEM, "t_1", "Sam Lee", false, true, Arrays.asList(theirs("a ,\"chat\":{ b", 5L)));
        assertEquals(ITEM, PhoneChats.without(line));
        assertEquals("pr_1 " + ITEM, PhoneChats.without("pr_1 " + line));
        assertEquals(ITEM, PhoneChats.without(ITEM));
    }

    @Test
    public void aReplyNeedsTheMessageItAnswersWhenTheAppGivesTheChatNoId() {
        String pkg = "com.facebook.orca", sam = PhoneChats.sender(pkg, "user:77");
        assertEquals("38a96052046ffe8fc32ef53bdba2d5b3", sam); // tests/test_phone_threads.py has the same one
        List<PhoneChats.Message> his = Arrays.asList(theirs("Lunch?", 5L)), later = Arrays.asList(theirs("Hello?", 9L));
        List<PhoneChats.Message> other = Arrays.asList(new PhoneChats.Message("Hi", 9L, "Sam Lee", "user:88", false));
        List<PhoneChats.Message> unknown = Arrays.asList(new PhoneChats.Message("Hi", 9L, "Sam Lee", null, false));
        assertTrue(PhoneChats.holds("t_1", false, pkg, other, 5L, sam)); // the app's own id says which chat
        assertTrue(PhoneChats.holds(null, false, pkg, his, 5L, sam));
        assertTrue(PhoneChats.holds(null, false, pkg, his, 5L, ""));
        assertTrue(PhoneChats.holds(null, false, pkg, later, 5L, sam)); // the same person wrote again
        assertFalse(PhoneChats.holds(null, true, pkg, later, 5L, sam)); // in a group that says nothing of which group
        assertFalse(PhoneChats.holds(null, false, pkg, other, 5L, sam));
        assertFalse(PhoneChats.holds(null, false, pkg, other, 9L, sam)); // another sender, at the same moment
        assertFalse(PhoneChats.holds(null, false, pkg, unknown, 5L, ""));
        assertFalse(PhoneChats.holds(null, false, pkg, unknown, 0L, null));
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
