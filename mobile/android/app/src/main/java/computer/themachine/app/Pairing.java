package computer.themachine.app;

import java.util.Map;

/**
 * One pairing of this phone with its Machine, as the phone's link file keeps it (PhoneLink): the token the signed-in
 * dashboard got for it, the Machine's address it was given on, a random id for this pairing and, for a hosted Machine,
 * the slug host its uploads go to (UploadHost), bound to that id. A new token is a new pairing: its slug is asked for
 * afresh. Each upload takes one snapshot (of) and goes only where that snapshot says (target); a lookup's or an
 * upload's answer counts only while the pairing is still the one it went with (current).
 *
 * A hosted Machine's uploads go only to its slug host, never its name: until the slug is known, and after a sign-in or
 * a move to another name until the cloud confirms the same slug there (check), they wait on the phone, queue kept. A
 * different slug there is another Machine: the pairing ends. Pure, over the link file's keys, for the tests.
 */
final class Pairing {

    static final String ID = "pairing", TOKEN = "token", DEVICE = "device", MACHINE = "machine", HOST = "upload_host",
        CHECK = "upload_check", TRIED = "upload_tried", FRESH = "upload_fresh", SIGNIN = "upload_signin";
    /** The owner's yes, per Machine address: these follow the same Machine to its new name. */
    private static final String[] YES = {"consent", "calls", "calls_machine", "calls_off"};

    final String id, token, machine, host;
    final boolean check;

    private Pairing(String id, String token, String machine, String host, boolean check) {
        this.id = id;
        this.token = token;
        this.machine = machine;
        this.host = host;
        this.check = check;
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

    /** Whether the owner said yes to this Machine for notifications or calls (PhoneUpload.linked). */
    static boolean linked(Map<String, Object> link, String machine) {
        if (machine == null) return false;
        return machine.equals(text(link, "consent")) || machine.equals(text(link, "calls")) || machine.equals(text(link, "calls_off"));
    }

    /**
     * The pairing for the saved Machine, or null (no token, another Machine saved, no yes). A link kept by an earlier
     * version has no id: it gets one here (newId), so its answers can be told apart from a later pairing's.
     */
    static Pairing of(Map<String, Object> link, String saved, String newId) {
        String token = text(link, TOKEN), machine = text(link, MACHINE);
        if (token == null || saved == null || !saved.equals(machine) || !linked(link, machine) || !PhoneNotes.TOKEN.matcher(token).matches()) return null;
        String id = text(link, ID);
        if (id == null) link.put(ID, id = newId);
        String host = text(link, HOST);
        return new Pairing(id, token, machine, UploadHost.hostedHost(host) ? host : null, flag(link, CHECK));
    }

    /** Whether this pairing must ask the cloud for its slug before any upload. */
    boolean needsLookup() {
        return UploadHost.hosted(machine) && (host == null || check);
    }

    /** Where an upload to `path` goes, or null to keep it on the phone for now. A hosted Machine: only its confirmed
     *  slug host, never the name; a Machine of the owner's own: its address, as given when paired. */
    String target(String path) {
        if (!UploadHost.hosted(machine)) return PushText.route(machine, path);
        if (host == null || check) return null;
        return "https://" + host + "/" + path;
    }

    /** Whether the answer to something sent with this pairing still counts: the same pairing and token now. */
    boolean current(Map<String, Object> link) {
        return id.equals(text(link, ID)) && token.equals(text(link, TOKEN));
    }

    /** Whether to ask now, and if so marks the time: at most once an hour while the answers are no host. */
    static boolean ask(Map<String, Object> link, Pairing p, long now) {
        if (!p.current(link) || !p.needsLookup()) return false;
        long tried = time(link, TRIED);
        if (tried > 0 && now >= tried && now - tried < UploadHost.RETRY) return false;
        link.put(TRIED, now);
        return true;
    }

    enum Lookup { STALE, WAIT, SIGNED_OUT, SAVED, OTHER_MACHINE }

    /**
     * The cloud's answer to the ask, applied to the link only while the pairing is still p (STALE otherwise: another
     * pairing, a removed phone, or another address saved meanwhile). SIGNED_OUT the first time the owner has to sign in
     * again (WAIT after that, so it is said once); SAVED with the slug kept or confirmed; OTHER_MACHINE when it names
     * another slug than the one this pairing uploads to: the pairing is over (the caller ends it, Pairing.unlink).
     */
    static Lookup answer(Map<String, Object> link, Pairing p, int status, String body) {
        if (!p.current(link) || !p.machine.equals(text(link, MACHINE))) return Lookup.STALE;
        String host = status == 200 ? UploadHost.parse(p.machine, body) : null;
        if (host == null) {
            if (!UploadHost.signedOut(status) || flag(link, SIGNIN)) return Lookup.WAIT;
            link.put(SIGNIN, Boolean.TRUE);
            return Lookup.SIGNED_OUT;
        }
        String saved = text(link, HOST);
        if (saved != null && !saved.equals(host)) return Lookup.OTHER_MACHINE;
        link.put(HOST, host);
        link.remove(CHECK);
        link.remove(TRIED);
        link.remove(SIGNIN);
        return Lookup.SAVED;
    }

    /** A new token from the signed-in page: a new pairing, its slug asked for afresh at its first upload. */
    static void keep(Map<String, Object> link, String token, String device, String machine, String newId) {
        link.put(TOKEN, token);
        link.put(DEVICE, device);
        link.put(MACHINE, machine);
        link.put(ID, newId);
        for (String key : new String[] {"ended", "batch", HOST, CHECK, TRIED, FRESH, SIGNIN}) link.remove(key);
    }

    /** The token goes (removed on the Machine, turned off there, another Machine): the pairing and its slug with it. */
    static void forget(Map<String, Object> link, boolean ended) {
        for (String key : new String[] {TOKEN, MACHINE, "batch", "calls_off", ID, HOST, CHECK, TRIED, FRESH, SIGNIN}) link.remove(key);
        if (ended) link.put("ended", Boolean.TRUE);
        else link.remove("ended");
    }

    /** Signed out, another Machine saved or another Machine at the same address: all of it, the owner's yes too. */
    static void unlink(Map<String, Object> link) {
        forget(link, true);
        link.remove("consent");
        link.remove(DEVICE);
    }

    /**
     * The saved hosted Machine's page loaded at another hosted name. The owner's yes follows it; the pairing too, but
     * it uploads nothing until the cloud shows the same slug there (check). A pairing without a slug yet asks there.
     */
    static void moved(Map<String, Object> link, String from, String to) {
        if (from == null || to == null || from.equals(to)) return;
        for (String key : YES) if (from.equals(text(link, key))) link.put(key, to);
        if (!from.equals(text(link, MACHINE))) return;
        link.put(MACHINE, to);
        link.put(CHECK, Boolean.TRUE);
        link.remove(TRIED);
    }

    /** The owner signed in again on the phone (perhaps another account, at the same address): nothing goes until the
     *  cloud shows the same slug for this sign-in, asked once the dashboard loads (opened), past the hourly wait. */
    static void signedIn(Map<String, Object> link) {
        if (text(link, TOKEN) == null) return;
        link.put(CHECK, Boolean.TRUE);
        link.put(FRESH, Boolean.TRUE);
        link.remove(TRIED);
    }

    /** The dashboard loaded with the owner's sign-in: true when an upload run should go now to ask for the slug (just
     *  signed in: past the hourly wait; else only when one is still needed and due). */
    static boolean opened(Map<String, Object> link, String saved, String newId, long now) {
        if (link.remove(FRESH) != null) link.remove(TRIED);
        Pairing p = of(link, saved, newId);
        if (p == null || !p.needsLookup()) return false;
        long tried = time(link, TRIED);
        return tried <= 0 || now < tried || now - tried >= UploadHost.RETRY;
    }
}
