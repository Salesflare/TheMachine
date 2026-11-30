package computer.themachine.app;

import android.content.Context;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.io.Writer;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.function.BooleanSupplier;

/**
 * The notifications waiting for the Machine, on the phone: one line each (PhoneNotes.item), oldest first, in the
 * app's own storage that is never backed up (noBackupFilesDir). It keeps them while the phone is offline or asleep
 * (Doze), up to PhoneNotes.QUEUE_MAX. Ending the phone's token empties it.
 *
 * A new notification is appended on a background thread (never on Android's main thread, where the listener is
 * called), without reading the file: the count is kept in memory once read. A sent batch goes by its lines
 * (PhoneNotes.remaining), never by a count, so a line that wasn't sent is never dropped.
 */
final class PhoneQueue {

    private PhoneQueue() {}

    private static final Object LOCK = new Object();
    private static final ExecutorService WRITER = Executors.newSingleThreadExecutor();
    private static int count = -1; // lines in the file, -1 until read once

    private static File file(Context c) {
        return new File(c.getApplicationContext().getNoBackupFilesDir(), "phone-notifications.jsonl");
    }

    /** Queues the line, then `then` (PhoneUpload.soon) once it is written. Returns at once. The link is checked again
     *  when it is written, under the queue's lock: one that ended meanwhile (PhoneUpload.forget clears the link, then
     *  the queue) never gets a line into the emptied queue. */
    static void add(Context c, String line, Runnable then) {
        Context app = c.getApplicationContext();
        WRITER.execute(() -> {
            if (append(app, line, () -> PhoneUpload.token(app) != null) && then != null) then.run();
        });
    }

    /** Appends the line while `linked` holds at write time: false when it was dropped instead. */
    static boolean append(Context c, String line, BooleanSupplier linked) {
        synchronized (LOCK) {
            if (!linked.getAsBoolean()) return false;
            append(c, line);
            return true;
        }
    }

    static void append(Context c, String line) {
        synchronized (LOCK) {
            if (count < 0) count = read(c).size();
            if (PhoneNotes.overflow(count, 1) > 0) {
                List<String> lines = read(c);
                lines = new ArrayList<>(lines.subList(PhoneNotes.overflow(lines.size(), 1), lines.size()));
                lines.add(line);
                write(c, lines);
                return;
            }
            try (Writer out = new OutputStreamWriter(new FileOutputStream(file(c), true), StandardCharsets.UTF_8)) {
                out.write(line);
                out.write('\n');
                count++;
            } catch (IOException e) {
                // the phone is out of space: this one stays on the phone only
            }
        }
    }

    static List<String> peek(Context c) {
        synchronized (LOCK) {
            List<String> lines = read(c);
            count = lines.size();
            return lines;
        }
    }

    /** These lines went to the Machine (or can never go). */
    static void drop(Context c, List<String> sent) {
        synchronized (LOCK) {
            write(c, PhoneNotes.remaining(read(c), sent));
        }
    }

    static void clear(Context c) {
        synchronized (LOCK) {
            //noinspection ResultOfMethodCallIgnored
            file(c).delete();
            count = 0;
        }
    }

    private static List<String> read(Context c) {
        List<String> lines = new ArrayList<>();
        File f = file(c);
        if (!f.exists()) return lines;
        try (BufferedReader in = new BufferedReader(new InputStreamReader(new FileInputStream(f), StandardCharsets.UTF_8))) {
            String line;
            while ((line = in.readLine()) != null) if (line.startsWith("{") && line.endsWith("}")) lines.add(line);
        } catch (IOException e) {
            // unreadable: start afresh
        }
        return lines;
    }

    private static void write(Context c, List<String> lines) {
        File f = file(c), next = new File(f.getPath() + ".new");
        try (Writer out = new OutputStreamWriter(new FileOutputStream(next), StandardCharsets.UTF_8)) {
            for (String line : lines) {
                out.write(line);
                out.write('\n');
            }
        } catch (IOException e) {
            //noinspection ResultOfMethodCallIgnored
            next.delete();
            return;
        }
        //noinspection ResultOfMethodCallIgnored
        next.renameTo(f);
        count = lines.size();
    }
}
