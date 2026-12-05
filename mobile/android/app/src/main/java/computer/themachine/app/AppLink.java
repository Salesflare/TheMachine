package computer.themachine.app;

import java.util.regex.Pattern;

/**
 * A hosted Machine's dashboard link the phone hands to the app (App Links, verified at app.themachine.computer: the
 * cloud repo's cloud/app_links.py), like a to-do's "Open in The Machine" or "Chat" in a task app. Pure: no Android, so
 * AppLinkTest runs anywhere. The same rule as linkPlace in ios/App/App/MachineShellPlugin.swift.
 */
final class AppLink {
    /** A to-do's place in the dashboard, as task_sync's copies write it: #card=&lt;id&gt; or #chat=&lt;id&gt;. */
    static final Pattern PLACE = Pattern.compile("(?:card|chat)=[a-f0-9]{16}");

    private AppLink() {}

    /**
     * Where the saved Machine opens for this link: "card=&lt;id&gt;" or "chat=&lt;id&gt;", or "" for its front page
     * (any other #part). null when it is not the saved Machine's own address, or no Machine is saved: that link goes to
     * the browser, as before the app was there. saved is the app's normal form ("https://host/", MachineShellPlugin
     * normalMachine), so the host matches exactly.
     */
    static String place(String link, String saved) {
        if (link == null || saved == null || !link.startsWith(saved)) return null;
        String rest = link.substring(saved.length());
        if (rest.isEmpty() || rest.equals("#")) return "";
        if (!rest.startsWith("#")) return null; // another page of it (a query, a path): the browser
        String part = rest.substring(1);
        return PLACE.matcher(part).matches() ? part : "";
    }
}
