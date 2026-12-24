package computer.themachine.app;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Pattern;

/**
 * One pairing of this phone with its Machine, as the phone's link file keeps it (PhoneLink): the token the signed-in
 * dashboard got for it, the Machine's address it was given on, a random id for this pairing and, for a hosted Machine,
 * the slug host its uploads go to (UploadHost). Each upload run takes one snapshot (of) and goes only where that
 * snapshot says (target); an answer counts only while the pairing, the sign-in and the address are still the ones it
 * went with (fresh).
 *
 * A hosted Machine's slug is bound when the phone is paired, never found later: the dashboard asks the cloud for it
 * (GET /_machine/upload-host) before and after it registers the phone, and hands it to the app with the token only when
 * both answers agree (www/inject.js). The token is valid only on the Machine that made it, so it never goes anywhere
 * else. A hosted pairing made before slugs (legacy) keeps uploading to its name, as before, and asks once for the phone
 * to be paired again (repair); its token is never sent anywhere new.
 *
 * The Machine a pairing is bound to (bound: its slug, or the address of a Machine of the owner's own) decides what a new
 * pairing keeps. The same Machine again (a new token, the phone set up again) keeps the owner's yes, where calls stand
 * and every queued line of its pairings (own). Another Machine, or one without a slug yet, needs the owner's yes again
 * on the app's own screen (said, just now): where calls stand starts afresh, and the queue of the Machine before never
 * goes to it. Pure, over the link file's keys, for the tests.
 */
final class Pairing {

    static final String ID = "pairing", TOKEN = "token", DEVICE = "device", MACHINE = "machine", HOST = "upload_host",
        BOUND = "upload_bound", PAUSED = "upload_paused", AUTH = "upload_auth", EPOCH = "upload_epoch", REPAIR = "upload_repair",
        LEGACY = "queue_legacy", OWN = "queue_own", SAID = "yes_said", SAID_AT = "yes_said_at";
    /** The owner's yes, per Machine address: these follow the same Machine to its new name. */
    private static final String[] YES = {"consent", "calls", "calls_machine", "calls_off"};
    /** Where reading the call log stands (PhoneCalls): goes with the yes to calls. */
    private static final String[] CALLS = {"calls", "calls_machine", "calls_after", "calls_since"};
    private static final Pattern ID_SHAPE = Pattern.compile("pr_[0-9a-f]{32}");
    /** A yes on the app's own screen counts for a pairing with another Machine only this soon after it. */
    static final long SAID_FOR = 15 * 60_000L;
    /** The pairings of the same Machine whose queued lines a new one still sends. */
    static final int OWN_MAX = 8;

    final String id, token, machine, host, legacy;
    final Set<String> own;
    final boolean auth, paused;
    final long epoch;

    private Pairing(Map<String, Object> link, String id, String token, String machine, String host) {
        this.id = id;
        this.token = token;
        this.machine = machine;
        this.host = host;
        this.own = new LinkedHashSet<>(words(link, OWN));
        this.auth = flag(link, AUTH);
        this.paused = flag(link, PAUSED);
        this.epoch = time(link, EPOCH);
        this.legacy = text(link, LEGACY);
    }

    static String text(Map<String, Object> link, String key) {
        Object v = link.get(key);
        return v instanceof String && !((String) v).isEmpty() ? (String) v : null;
    }

    static boolean flag(Map<String, Object> link, String key) {
        return Boolean.TRUE.equals(link.get(key));
    }

    static long time(Map<String, Object> link, String key) {
        Object v = link.get(key);
        return v instanceof Number ? ((Number) v).longValue() : 0L;
    }

    private static List<String> words(Map<String, Object> link, String key) {
        String v = text(link, key);
        return v == null ? new ArrayList<>() : new ArrayList<>(Arrays.asList(v.trim().split(" +")));
    }

    /** The link as PhoneCalls reads and keeps where calls stand, inside one PhoneLink.edit. */
    static PhoneCalls.Link calls(Map<String, Object> link) {
        return new PhoneCalls.Link() {
            @Override
            public String get(String key) {
                return text(link, key);
            }

            @Override
            public void put(Object... pairs) {
                for (int i = 0; i + 1 < pairs.length; i += 2) {
                    if (pairs[i + 1] == null) link.remove((String) pairs[i]);
                    else link.put((String) pairs[i], pairs[i + 1]);
                }
            }
        };
    }

    /** Whether the owner said yes to this Machine for notifications or calls (PhoneUpload.linked). */
    static boolean linked(Map<String, Object> link, String machine) {
        if (machine == null) return false;
        return machine.equals(text(link, "consent")) || machine.equals(text(link, "calls")) || machine.equals(text(link, "calls_off"));
    }

    /**
     * The pairing for the saved Machine, or null (no token, another Machine saved, no yes). A link kept by an earlier
     * version has no id: it gets one here (newId), and the lines it queued, which carry none, are this pairing's (legacy).
     */
    static Pairing of(Map<String, Object> link, String saved, String newId) {
        String token = text(link, TOKEN), machine = text(link, MACHINE);
        if (token == null || saved == null || !saved.equals(machine) || !linked(link, machine) || !PhoneNotes.TOKEN.matcher(token).matches()) return null;
        String id = text(link, ID);
        if (id == null) {
            link.put(ID, id = newId);
            link.put(LEGACY, id);
        }
        if (!words(link, OWN).contains(id)) link.put(OWN, id);
        String host = text(link, HOST);
        return new Pairing(link, id, token, machine, UploadHost.hosted(machine) && UploadHost.hostedHost(host) ? host : null);
    }

    boolean hosted() {
        return UploadHost.hosted(machine);
    }

    /** A hosted pairing made before slugs: it uploads to the name, as before, until the phone is paired again. */
    boolean repair() {
        return hosted() && host == null;
    }

    /** Where an upload to `path` goes, or null while a sign-in is under way or the pairing waits to be paired again
     *  (paused). A hosted Machine: its slug host, bound when paired (a legacy pairing: its name, as before); a Machine of
     *  the owner's own: its address, as given when paired. */
    String target(String path) {
        if (auth || paused) return null;
        if (host == null) return PushText.route(machine, path);
        return "https://" + host + "/" + path;
    }

    /** Whether the answer to something sent with this pairing still counts: the same pairing and token now. */
    boolean current(Map<String, Object> link) {
        return id.equals(text(link, ID)) && token.equals(text(link, TOKEN));
    }

    /** current, no sign-in started since this snapshot, and the same address and slug: checked before and after each
     *  request; anything else ends the run, and the next one takes the link as it is then. */
    boolean fresh(Map<String, Object> link) {
        String nowHost = text(link, HOST);
        return current(link) && !flag(link, AUTH) && !flag(link, PAUSED) && epoch == time(link, EPOCH) && machine.equals(text(link, MACHINE))
            && (host == null ? nowHost == null : host.equals(nowHost));
    }

    /** Whether the one-time "pair again" notice is due for this legacy pairing; marks it shown. */
    static boolean repairDue(Map<String, Object> link, Pairing p) {
        if (!p.repair() || !p.current(link) || flag(link, REPAIR)) return false;
        link.put(REPAIR, Boolean.TRUE);
        return true;
    }

    /** A queued line as kept on the phone: the pairing's id, a space, the line. */
    static String tag(String id, String line) {
        return id + " " + line;
    }

    /** The pairing a kept line was queued for: "" for a line kept by an earlier version (no tag). */
    static String tagOf(String kept) {
        int space = kept.indexOf(' ');
        return kept.startsWith("{") || space < 0 ? "" : kept.substring(0, space);
    }

    /** The line itself, as it goes to the Machine. */
    static String lineOf(String kept) {
        return tagOf(kept).isEmpty() ? kept : kept.substring(tagOf(kept).length() + 1);
    }

    /** Whether a kept line is well formed: an untagged line, or one with a pairing id's shape. */
    static boolean wellFormed(String kept) {
        String line = lineOf(kept), tag = tagOf(kept);
        return line.startsWith("{") && line.endsWith("}") && (tag.isEmpty() || ID_SHAPE.matcher(tag).matches());
    }

    private static String owner(String tag, String legacy) {
        return tag.isEmpty() ? legacy : tag;
    }

    /** Whether this run may send the kept line: queued for this pairing or an earlier one of the same Machine. */
    boolean owns(String kept) {
        String o = owner(tagOf(kept), legacy);
        return o != null && own.contains(o);
    }

    /** Whether a kept line stays in the queue: one the pairing now may send. */
    static boolean kept(Map<String, Object> link, String kept) {
        String o = owner(tagOf(kept), text(link, LEGACY));
        return o != null && text(link, TOKEN) != null && words(link, OWN).contains(o);
    }

    /** The owner said yes on the app's own screen (kind: notes or calls), now: a pairing with another Machine may take it
     *  for a while (keep). The "straight on" path of a yes said before never counts. */
    static void said(Map<String, Object> link, String kind, long now) {
        long at = time(link, SAID_AT);
        List<String> kinds = at > 0 && now >= at && now - at < SAID_FOR ? words(link, SAID) : new ArrayList<>();
        if (!kinds.contains(kind)) kinds.add(kind);
        link.put(SAID, String.join(" ", kinds));
        link.put(SAID_AT, now);
    }

    private static List<String> saidNow(Map<String, Object> link, long now) {
        long at = time(link, SAID_AT);
        return at > 0 && now >= at && now - at < SAID_FOR ? words(link, SAID) : new ArrayList<>();
    }

    /** Whether the phone was paired with a Machine bound at pairing (its slug, or its own address), so a yes said
     *  before can go straight on: another Machine at pairing time asks again anyway (keep). A legacy pairing has none. */
    static boolean bound(Map<String, Object> link) {
        return text(link, BOUND) != null;
    }

    enum Kept { SAME, OTHER, ASK_AGAIN, REFUSED }

    /**
     * A new token from the signed-in page, for `machine` and, for a hosted one, the slug host the cloud gave the page
     * (host). SAME: the Machine this phone was paired with: the yes, where calls stand and the queue of its pairings go
     * on. OTHER: another Machine, or one not known yet (a legacy pairing, the first one): only the yes said on the app's
     * own screen just now goes with it. Only a known other Machine (another slug or address than the one bound) starts
     * where calls stand afresh and never gets the earlier queue; a legacy pairing's backlog goes on to the new one, as
     * the owner pairs it again signed in to the same account. ASK_AGAIN: no yes said just now: nothing kept, the yes
     * goes, the app's screen asks again (a known other Machine's pairing ends too). REFUSED: no yes for this Machine at
     * all, or a hosted Machine without a slug: nothing kept.
     */
    static Kept keep(Map<String, Object> link, String token, String device, String machine, String host, String newId, long now) {
        boolean hosted = UploadHost.hosted(machine);
        if (hosted && !UploadHost.hostedHost(host)) return Kept.REFUSED;
        if (!linked(link, machine)) return Kept.REFUSED;
        String bind = hosted ? host : machine, was = text(link, BOUND);
        boolean same = bind.equals(was), other = was != null && !same;
        if (!same) {
            List<String> kinds = saidNow(link, now);
            if (kinds.isEmpty()) {
                if (other) forget(link, true); // the pairing before ends too (its yes was for the Machine before)
                for (String key : YES) link.remove(key);
                return Kept.ASK_AGAIN;
            }
            if (!kinds.contains("notes")) link.remove("consent");
            if (kinds.contains("calls") && machine.equals(text(link, "calls"))) {
                if (other) { // where reading stands starts afresh: none of the Machine before's
                    link.put("calls_machine", machine);
                    link.remove("calls_after");
                    link.put("calls_since", String.valueOf(PhoneCalls.since(now)));
                }
            } else for (String key : CALLS) link.remove(key);
            link.remove("calls_off");
        }
        List<String> own = new ArrayList<>();
        if (other) link.remove(LEGACY);
        else { // the same Machine, or one not known to be another: the backlog of its pairings goes on
            own = words(link, OWN);
            String before = text(link, ID);
            if (before != null && !own.contains(before)) own.add(before);
        }
        own.add(newId);
        while (own.size() > OWN_MAX) own.remove(0);
        link.put(TOKEN, token);
        link.put(DEVICE, device);
        link.put(MACHINE, machine);
        link.put(ID, newId);
        link.put(BOUND, bind);
        link.put(OWN, String.join(" ", own));
        if (hosted) link.put(HOST, host);
        else link.remove(HOST);
        for (String key : new String[] {"ended", "batch", REPAIR, PAUSED, SAID, SAID_AT}) link.remove(key);
        return same ? Kept.SAME : Kept.OTHER;
    }

    /** The token goes (removed on the Machine, turned off there, a legacy pairing at another name): the pairing and its
     *  queue with it; when ended, the yes to calls and where reading them stood too (the calls screen asks again). The
     *  Machine it was bound to stays: pairing that one again needs no new yes. */
    static void forget(Map<String, Object> link, boolean ended) {
        for (String key : new String[] {TOKEN, MACHINE, "batch", "calls_off", ID, HOST, REPAIR, PAUSED, LEGACY, OWN}) link.remove(key);
        if (ended) {
            for (String key : CALLS) link.remove(key);
            link.remove("chats");
            link.remove("chats_unwanted");
            link.put("ended", Boolean.TRUE);
        } else link.remove("ended");
    }

    /** Signed out in the app, or another Machine saved: all of it, the owner's yes and the Machine it was bound to too. */
    static void unlink(Map<String, Object> link) {
        forget(link, true);
        for (String key : new String[] {"consent", "chats", "chats_unwanted", DEVICE, BOUND, SAID, SAID_AT}) link.remove(key);
    }

    /**
     * The saved hosted Machine at another hosted name (a sign-in there, or its page loaded there): perhaps a rename,
     * perhaps another Machine, so it isn't taken as either. The owner's yes follows the address; the pairing and its
     * queue stay, but nothing goes until the phone is paired again there (paused; true: the caller says so once). The
     * same slug then picks up where it stopped (keep).
     */
    static boolean moved(Map<String, Object> link, String from, String to) {
        if (from == null || to == null || from.equals(to)) return false;
        for (String key : YES) if (from.equals(text(link, key))) link.put(key, to);
        if (!from.equals(text(link, MACHINE))) return false;
        link.put(MACHINE, to);
        if (text(link, TOKEN) == null) return false;
        link.put(PAUSED, Boolean.TRUE);
        link.put(REPAIR, Boolean.TRUE);
        return true;
    }

    /** A sign-in started on the phone: nothing is sent until the dashboard loads with the new sign-in (opened), and a
     *  run on its way stops at its next request (fresh). */
    static void signingIn(Map<String, Object> link) {
        link.put(AUTH, Boolean.TRUE);
        link.put(EPOCH, time(link, EPOCH) + 1);
    }

    /** The dashboard loaded with the owner's sign-in: a sign-in under way is done. True when the phone has a token and
     *  an upload run should go now (it waited for the sign-in). */
    static boolean opened(Map<String, Object> link) {
        if (link.remove(AUTH) == null) return false;
        link.put(EPOCH, time(link, EPOCH) + 1);
        return text(link, TOKEN) != null;
    }
}
