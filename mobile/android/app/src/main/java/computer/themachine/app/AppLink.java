package computer.themachine.app;

import java.util.List;
import java.util.regex.Pattern;

/**
 * A hosted Machine's dashboard link the phone hands to the app (App Links, verified at app.themachine.computer: the
 * cloud repo's cloud/app_links.py), like a to-do's "Open in The Machine" or "Chat" in a task app. Pure: no Android, so
 * AppLinkTest runs anywhere. The same rule as linkPlace in ios/App/App/MachineShellPlugin.swift.
 */
final class AppLink {
    /** A to-do's place in the dashboard, as task_sync's copies write it: #card=&lt;id&gt; or #chat=&lt;id&gt;. */
    static final Pattern PLACE = Pattern.compile("(?:card|chat)=[a-f0-9]{16}");

    private static final Pattern ID = Pattern.compile("[a-f0-9]{16}");

    private AppLink() {}

    /** The to-do's chat for the watch's "Continue on phone" (computer.themachine.app://chat?id=...), or with signin the sign-in it waits on; or null. */
    static String chat(String id, boolean signin) {
        return id != null && ID.matcher(id).matches() ? (signin ? "signin-for=" : "chat=") + id : null;
    }

    /** The dashboard's part the robot widget opens (computer.themachine.app://go?to=...), or null. */
    static String tab(String to) {
        return "chat".equals(to) || "todos".equals(to) ? to : null;
    }

    /**
     * Where the saved Machine opens for this link: "card=&lt;id&gt;" or "chat=&lt;id&gt;", or "" for its bare front
     * page (the app opens as it is). null otherwise: another Machine's address, another page of it (a path, a query),
     * another #part of its dashboard (like #settings/hours), or no Machine saved. That link goes to the browser as it
     * is, as before the app was there. saved is the app's normal form ("https://host/", MachineShellPlugin
     * normalMachine), so the host matches exactly.
     */
    static String place(String link, String saved) {
        if (link == null || saved == null || !link.startsWith(saved)) return null;
        String rest = link.substring(saved.length());
        if (rest.isEmpty() || rest.equals("#")) return "";
        if (!rest.startsWith("#")) return null;
        String part = rest.substring(1);
        return PLACE.matcher(part).matches() ? part : null;
    }

    /**
     * The browser a link the app doesn't open goes to, by package: the phone's default browser (what an https link
     * opens with no app claiming it), else the first other browser. Never this app, so the link can't come back here;
     * null with no browser at all. "android" is the system's chooser, not a browser.
     */
    static String browser(String preferred, List<String> browsers, String own) {
        if (preferred != null && !preferred.equals(own) && !preferred.equals("android")) return preferred;
        for (String b : browsers) if (b != null && !b.equals(own) && !b.equals("android")) return b;
        return null;
    }
}
