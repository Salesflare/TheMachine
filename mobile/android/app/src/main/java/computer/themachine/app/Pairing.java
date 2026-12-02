package computer.themachine.app;

import java.util.Map;
import java.util.regex.Pattern;

/**
 * One pairing of this phone with its Machine, as the phone's link file keeps it (PhoneLink): the token the signed-in
 * dashboard got for it, the Machine's address it was given on, a random id for this pairing and, for a hosted Machine,
 * the slug host its uploads go to (UploadHost), bound to that id. A new token is a new pairing: its slug is found
 * afresh. Each upload run takes one snapshot (of) and goes only where that snapshot says (target); a lookup's, a
 * probe's or an upload's answer counts only while the pairing is still the one it went with (current, fresh).
 *
 * A hosted Machine's uploads go only to its slug host, never its name. A slug is taken only once the Machine there
 * accepted this pairing's token: the signed-in dashboard names it (GET /_machine/upload-host, a candidate), then an
 * upload with nothing queued in it (a probe) goes there with the token. Only a Machine that knows the token accepts
 * it, so a reassigned name's new owner never gets the queue. A token turned away there holds everything and asks for
 * the phone to be paired again; nothing is cleared. After a sign-in or a move to another hosted name the cloud must
 * show the same slug again (check); another slug is another Machine and ends the pairing. While a sign-in is under way
 * (auth) nothing is asked or sent, and a lookup from before it counts for nothing (epoch).
 *
 * The queued notifications carry the id of the pairing they were queued for (tag): a run sends only its own pairing's
 * lines (owns). A new pairing keeps the one before's lines aside (prior) and takes them only once its slug turns out
 * to be the same Machine's; else they go. Pure, over the link file's keys, for the tests.
 */
final class Pairing {

    static final String ID = "pairing", TOKEN = "token", DEVICE = "device", MACHINE = "machine", HOST = "upload_host",
        CHECK = "upload_check", TRIED = "upload_tried", FRESH = "upload_fresh", SIGNIN = "upload_signin",
        CANDIDATE = "upload_candidate", AUTH = "upload_auth", EPOCH = "upload_epoch", REPAIR = "upload_repair",
        LEGACY = "queue_legacy", PRIOR = "queue_prior", PRIOR_HOST = "queue_prior_host", PRIOR_MACHINE = "queue_prior_machine",
        PRIOR_OK = "queue_prior_ok";
    /** The owner's yes, per Machine address: these follow the same Machine to its new name. */
    private static final String[] YES = {"consent", "calls", "calls_machine", "calls_off"};
    /** Where reading the call log stands (PhoneCalls): goes with the yes to calls. */
    private static final String[] CALLS = {"calls", "calls_machine", "calls_after", "calls_since"};
    private static final Pattern ID_SHAPE = Pattern.compile("pr_[0-9a-f]{32}");

    final String id, token, machine, host, candidate, legacy, prior;
    final boolean check, auth, priorOk;
    final long epoch;

    private Pairing(Map<String, Object> link, String id, String token, String machine, String host) {
        this.id = id;
        this.token = token;
        this.machine = machine;
        this.host = host;
        String c = text(link, CANDIDATE);
        this.candidate = UploadHost.hostedHost(c) ? c : null;
        this.check = flag(link, CHECK);
        this.auth = flag(link, AUTH);
        this.epoch = time(link, EPOCH);
        this.legacy = text(link, LEGACY);
        this.prior = text(link, PRIOR);
        this.priorOk = flag(link, PRIOR_OK);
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
        String host = text(link, HOST);
        return new Pairing(link, id, token, machine, UploadHost.hostedHost(host) ? host : null);
    }

    boolean hosted() {
        return UploadHost.hosted(machine);
    }

    /** Whether this pairing must find its slug before any upload: a hosted Machine without a confirmed one. */
    boolean needsLookup() {
        return hosted() && !auth && (host == null || check);
    }

    /** Where an upload to `path` goes, or null to keep it on the phone for now. A hosted Machine: only its confirmed
     *  slug host, never the name; a Machine of the owner's own: its address, as given when paired. */
    String target(String path) {
        if (!hosted()) return PushText.route(machine, path);
        if (auth || host == null || check || candidate != null) return null;
        return "https://" + host + "/" + path;
    }

    /** Where the probe for the candidate slug goes (only there, with the token): null when there is none. */
    String probe(String path) {
        if (!hosted() || auth || candidate == null) return null;
        return "https://" + candidate + "/" + path;
    }

    /** Whether the answer to something sent with this pairing still counts: the same pairing and token now. */
    boolean current(Map<String, Object> link) {
        return id.equals(text(link, ID)) && token.equals(text(link, TOKEN));
    }

    /** current, and no sign-in started since this snapshot, the same address and candidate: a lookup's or probe's
     *  answer counts only then. */
    boolean fresh(Map<String, Object> link) {
        return current(link) && !flag(link, AUTH) && epoch == time(link, EPOCH) && machine.equals(text(link, MACHINE))
            && (candidate == null ? text(link, CANDIDATE) == null : candidate.equals(text(link, CANDIDATE)));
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

    /** Whether this run may send the kept line: queued for this pairing, or for the one before once its slug turned
     *  out to be the same Machine's. */
    boolean owns(String kept) {
        String o = owner(tagOf(kept), legacy);
        return o != null && (o.equals(id) || (priorOk && o.equals(prior)));
    }

    /** Whether a kept line stays in the queue: this pairing's, or the one before's until it is settled. */
    static boolean kept(Map<String, Object> link, String kept) {
        String o = owner(tagOf(kept), text(link, LEGACY));
        return o != null && (o.equals(text(link, ID)) || o.equals(text(link, PRIOR)));
    }

    /** Whether to ask now, and if so marks the time: at most once an hour while the answers are no host. */
    static boolean ask(Map<String, Object> link, Pairing p, long now) {
        if (!p.fresh(link) || !p.needsLookup() || p.candidate != null) return false;
        long tried = time(link, TRIED);
        if (tried > 0 && now >= tried && now - tried < UploadHost.RETRY) return false;
        link.put(TRIED, now);
        return true;
    }

    enum Lookup { STALE, WAIT, SIGNED_OUT, SAVED, CANDIDATE, OTHER_MACHINE }

    /**
     * The cloud's answer to the ask, applied to the link only while the pairing is still p (STALE otherwise: another
     * pairing, a removed phone, a sign-in started or another address saved meanwhile). SIGNED_OUT the first time the
     * owner has to sign in again (WAIT after that, so it is said once); SAVED when it confirms the slug this pairing
     * already uploads to; CANDIDATE when this pairing has none yet: the probe tries it; OTHER_MACHINE when it names
     * another slug than the one this pairing uploads to: the pairing is over (the caller ends it, Pairing.unlink).
     */
    static Lookup answer(Map<String, Object> link, Pairing p, int status, String body) {
        if (!p.fresh(link)) return Lookup.STALE;
        String host = status == 200 ? UploadHost.parse(p.machine, body) : null;
        if (host == null) {
            if (!UploadHost.signedOut(status) || flag(link, SIGNIN)) return Lookup.WAIT;
            link.put(SIGNIN, Boolean.TRUE);
            return Lookup.SIGNED_OUT;
        }
        String saved = text(link, HOST);
        if (saved != null && !saved.equals(host)) return Lookup.OTHER_MACHINE;
        link.remove(SIGNIN);
        if (saved == null) {
            link.put(CANDIDATE, host);
            return Lookup.CANDIDATE;
        }
        link.remove(CHECK);
        link.remove(TRIED);
        link.remove(REPAIR);
        return Lookup.SAVED;
    }

    enum Probe { STALE, CONFIRMED, REPAIR, WAIT }

    /**
     * The answer to the probe of p's candidate (an upload with nothing queued in it, with the token). CONFIRMED: the
     * Machine there took the token, so it is this pairing's Machine; its slug is kept, and the lines of the pairing
     * before go with it only when that one had the same slug. REPAIR the first time the Machine there doesn't know the
     * token (unknown_phone, turned_off): nothing is cleared, the owner is asked to pair the phone again (WAIT after
     * that). WAIT otherwise: asked again later.
     */
    static Probe probed(Map<String, Object> link, Pairing p, int status, String body) {
        if (p.candidate == null || !p.fresh(link)) return Probe.STALE;
        link.remove(CANDIDATE);
        switch (PhoneNotes.next(status, body)) {
            case SENT:
                link.put(HOST, p.candidate);
                for (String key : new String[] {CHECK, TRIED, SIGNIN, REPAIR}) link.remove(key);
                if (text(link, PRIOR) != null) {
                    if (p.candidate.equals(text(link, PRIOR_HOST))) link.put(PRIOR_OK, Boolean.TRUE);
                    else dropPrior(link);
                }
                return Probe.CONFIRMED;
            case ENDED:
                if (flag(link, REPAIR)) return Probe.WAIT;
                link.put(REPAIR, Boolean.TRUE);
                return Probe.REPAIR;
            default:
                return Probe.WAIT;
        }
    }

    private static void dropPrior(Map<String, Object> link) {
        for (String key : new String[] {PRIOR, PRIOR_HOST, PRIOR_MACHINE, PRIOR_OK}) link.remove(key);
    }

    /**
     * A new token from the signed-in page: a new pairing, its slug found afresh. The lines queued for the one before
     * stay aside (prior): a Machine of the owner's own at the same address takes them at once, a hosted one only once
     * the probe shows the same slug (probed).
     */
    static void keep(Map<String, Object> link, String token, String device, String machine, String newId) {
        String before = text(link, ID);
        dropPrior(link);
        if (before != null) {
            link.put(PRIOR, before);
            String host = text(link, HOST), was = text(link, MACHINE);
            if (host != null) link.put(PRIOR_HOST, host);
            if (was != null) link.put(PRIOR_MACHINE, was);
            if (!UploadHost.hosted(machine)) {
                if (machine.equals(was)) link.put(PRIOR_OK, Boolean.TRUE);
                else dropPrior(link);
            }
        }
        link.put(TOKEN, token);
        link.put(DEVICE, device);
        link.put(MACHINE, machine);
        link.put(ID, newId);
        for (String key : new String[] {"ended", "batch", HOST, CHECK, TRIED, FRESH, SIGNIN, CANDIDATE, REPAIR}) link.remove(key);
    }

    /** The token goes (removed on the Machine, turned off there, another Machine): the pairing, its slug and its
     *  queue's claim with it; when ended, the yes to calls and where reading them stood too (the calls screen asks
     *  again). */
    static void forget(Map<String, Object> link, boolean ended) {
        for (String key : new String[] {TOKEN, MACHINE, "batch", "calls_off", ID, HOST, CHECK, TRIED, FRESH, SIGNIN, CANDIDATE, REPAIR, LEGACY}) {
            link.remove(key);
        }
        dropPrior(link);
        if (ended) {
            for (String key : CALLS) link.remove(key);
            link.put("ended", Boolean.TRUE);
        } else link.remove("ended");
    }

    /** Signed out, another Machine saved or another Machine at the same address: all of it, the owner's yes too. */
    static void unlink(Map<String, Object> link) {
        forget(link, true);
        link.remove("consent");
        link.remove(DEVICE);
    }

    /**
     * The saved hosted Machine at another hosted name (its page loaded there, or a sign-in there). The owner's yes, the
     * pairing and its queue follow, but nothing goes until the cloud shows the same slug there (check): another slug
     * ends it then. A pairing without a slug yet finds it there.
     */
    static void moved(Map<String, Object> link, String from, String to) {
        if (from == null || to == null || from.equals(to)) return;
        for (String key : YES) if (from.equals(text(link, key))) link.put(key, to);
        if (!from.equals(text(link, MACHINE))) return;
        link.put(MACHINE, to);
        link.put(CHECK, Boolean.TRUE);
        link.remove(TRIED);
        link.remove(CANDIDATE);
    }

    /** A sign-in started on the phone: nothing is asked or sent until the dashboard loads with the new sign-in
     *  (opened), and a lookup on its way now counts for nothing. */
    static void signingIn(Map<String, Object> link) {
        link.put(AUTH, Boolean.TRUE);
        link.put(EPOCH, time(link, EPOCH) + 1);
        link.remove(CANDIDATE);
        link.remove(TRIED);
    }

    /** The sign-in came back (perhaps another account, at the same address): once the dashboard loads with it
     *  (opened), the cloud must show the same slug first, asked at once, past the hourly wait. */
    static void signedIn(Map<String, Object> link) {
        if (text(link, TOKEN) == null) return;
        link.put(CHECK, Boolean.TRUE);
        link.put(FRESH, Boolean.TRUE);
        link.remove(TRIED);
        link.remove(CANDIDATE);
    }

    /** The dashboard loaded with the owner's sign-in: a sign-in under way is done (its slug checked again), and true
     *  when an upload run should go now to find the slug (just signed in: past the hourly wait; else only when one is
     *  still needed and due). */
    static boolean opened(Map<String, Object> link, String saved, String newId, long now) {
        boolean fresh = link.remove(FRESH) != null;
        if (link.remove(AUTH) != null) {
            fresh = true;
            link.put(EPOCH, time(link, EPOCH) + 1);
            link.remove(CANDIDATE);
            if (text(link, TOKEN) != null) link.put(CHECK, Boolean.TRUE);
        }
        if (fresh) link.remove(TRIED);
        Pairing p = of(link, saved, newId);
        if (p == null || !p.needsLookup()) return false;
        long tried = time(link, TRIED);
        return tried <= 0 || now < tried || now - tried >= UploadHost.RETRY;
    }
}
