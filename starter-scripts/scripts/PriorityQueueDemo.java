import java.util.PriorityQueue;

public class PriorityQueueDemo {
    static class Task implements Comparable<Task> {
        String name;
        int priority; // lower number = higher priority

        Task(String name, int priority) {
            this.name = name;
            this.priority = priority;
        }

        public int compareTo(Task other) {
            return Integer.compare(this.priority, other.priority);
        }
    }

    public static void main(String[] args) {
        PriorityQueue<Task> queue = new PriorityQueue<>();
        queue.add(new Task("Update README", 3));
        queue.add(new Task("Fix login bug", 1));
        queue.add(new Task("Write unit test", 2));

        while (!queue.isEmpty()) {
            Task t = queue.poll();
            System.out.println("[" + t.priority + "] " + t.name);
        }
    }
}