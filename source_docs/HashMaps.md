# HashMaps  
  
## HashMap Sorted By Key  
  
```
public static void main(String[] args) {
        Map<String, Integer> scores = new HashMap<>();
        scores.put("Charlie", 88);
        scores.put("Mireya", 95);
        scores.put("Suvesha", 90);
        scores.put("Ringtarih", 87);

        // Get the entry set and then print it out to show what it looks like.
        // We will use the Set to create a sortable list further below.
        Set<Map.Entry<String, Integer>> entrySet = scores.entrySet();

        // Print the set
        System.out.println("\nEntry Set:");
        for (Map.Entry<String, Integer> entry : entrySet) {
            System.out.println("Key: " + entry.getKey() + ", Value: " + entry.getValue());
        }

        // To sort the HashMap by keys, create a list of Map.Entry objects
        // A Map.Entry object is a data structure with a key-value pair.
        List<Map.Entry<String, Integer>> entryList = new ArrayList<>(scores.entrySet());

        // Now sort the list.
        // List interces don't have a pre-defined natural order. A comparator must by
        // specified.
        entryList.sort(Map.Entry.comparingByKey());

        System.out.println("\nSorted by key:");
        for (Map.Entry<String, Integer> entry : entryList) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
}

```
  
## HashMap Sorted By Value  
  
```
public static void main(String[] args) {
        Map<String, Integer> scores = new HashMap<>();
        scores.put("Charlie", 88);
        scores.put("Mireya", 95);
        scores.put("Suvesha", 90);
        scores.put("Ringtarih", 87);

        // Get the entry set and then print it out to show what it looks like.
        // We will use the Set to create a sortable list further below.
        Set<Map.Entry<String, Integer>> entrySet = scores.entrySet();

        // Print the set
        System.out.println("\nEntry Set:");
        for (Map.Entry<String, Integer> entry : entrySet) {
            System.out.println("Key: " + entry.getKey() + ", Value: " + entry.getValue());
        }

        // To sort the HashMap by keys, create a list of Map.Entry objects
        // A Map.Entry object is a data structure with a key-value pair.
        List<Map.Entry<String, Integer>> entryList = new ArrayList<>(scores.entrySet());

        // Now sort the list.
        // List interces don't have a pre-defined natural order. A comparator must by
        // specified.
        entryList.sort(Map.Entry.comparingByValue());

        System.out.println("\nSorted by value:");
        for (Map.Entry<String, Integer> entry : entryList) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
}

```
  
## HashMap Sorted By A Class Method  
  
```
public static void main(String[] args) {
        Map<String, StudentInfo> studentMap = new HashMap<>();
        studentMap.put("Charlie", new StudentInfo("Math", 3.7));
        studentMap.put("Mireya", new StudentInfo("Computer Science", 3.4));
        studentMap.put("Suvesha", new StudentInfo("Biology", 3.1));
        studentMap.put("Ringtarih", new StudentInfo("Geology", 4.0));

        // Get the entry set and then print it out to show what it looks like.
        // We will use the Set to create a sortable list further below.
        Set<Map.Entry<String, StudentInfo>> entrySet = studentMap.entrySet();

        // Print the set
        System.out.println("\nEntry Set (unordered):");
        for (Map.Entry<String, StudentInfo> entry : entrySet) {
            System.out.println("Key: " + entry.getKey() +
                    ", Major: " + entry.getValue().getMajor() +
                    ", GPA: " + entry.getValue().getGpa());
        }

        // To sort the HashMap by keys, create a list of Map.Entry objects
        // A Map.Entry object is a data structure with a key-value pair.
        List<Map.Entry<String, StudentInfo>> entryList = new ArrayList<>(studentMap.entrySet());

        // Now sort the list.
        // List interces don't have a pre-defined natural order. A comparator must by
        // specified.
        entryList.sort(Map.Entry.comparingByValue(Comparator.comparingDouble(StudentInfo::getGpa)));

        System.out.println("\nSorted by GPA value:");
        for (Map.Entry<String, StudentInfo> entry : entryList) {
            System.out.println("Key: " + entry.getKey() +
                    ", Major: " + entry.getValue().getMajor() +
                    ", GPA: " + entry.getValue().getGpa());
        }
    }

    // Helper class to store major and GPA
    static class StudentInfo {
        private String major;
        private double gpa;

        public StudentInfo(String major, double gpa) {
            this.major = major;
            this.gpa = gpa;
        }

        public String getMajor() {
            return major;
        }

        public double getGpa() {
            return gpa;
        }
}

```
  
## HashMap Sorted By Defined By Natural Order  
  
```
public static void main(String[] args) {
        Map<String, StudentInfo> studentMap = new HashMap<>();
        studentMap.put("Charlie", new StudentInfo("Math", 3.7));
        studentMap.put("Mireya", new StudentInfo("Computer Science", 3.4));
        studentMap.put("Suvesha", new StudentInfo("Biology", 3.1));
        studentMap.put("Ringtarih", new StudentInfo("Geology", 4.0));

        // Get the entry set and then print it out to show what it looks like.
        // We will use the Set to create a sortable list further below.
        Set<Map.Entry<String, StudentInfo>> entrySet = studentMap.entrySet();

        // Print the set
        System.out.println("\nEntry Set (unordered):");
        for (Map.Entry<String, StudentInfo> entry : entrySet) {
            System.out.println("Key: " + entry.getKey() +
                    ", Major: " + entry.getValue().getMajor() +
                    ", GPA: " + entry.getValue().getGpa());
        }

        // To sort the HashMap by keys, create a list of Map.Entry objects
        // A Map.Entry object is a data structure with a key-value pair.
        List<Map.Entry<String, StudentInfo>> entryList = new ArrayList<>(studentMap.entrySet());

        // Now sort the list.
        // List interces don't have a pre-defined natural order. A comparator must by
        // specified.
        entryList.sort(Map.Entry.comparingByValue(Comparator.comparingDouble(StudentInfo::getGpa)));

        System.out.println("\nSorted by GPA value:");
        for (Map.Entry<String, StudentInfo> entry : entryList) {
            System.out.println("Key: " + entry.getKey() +
                    ", Major: " + entry.getValue().getMajor() +
                    ", GPA: " + entry.getValue().getGpa());
        }

        // Since we have defined a natural ordering for StudentInfo with the compareTo()
        // method
        // if we don't pass an argument to comparingByValue() then we will use whatever
        // natural ordering we have specified.
        entryList.sort(Map.Entry.comparingByValue());

        System.out.println("\nSorted by natural ordering (by major):");
        for (Map.Entry<String, StudentInfo> entry : entryList) {
            System.out.println("Key: " + entry.getKey() +
                    ", Major: " + entry.getValue().getMajor() +
                    ", GPA: " + entry.getValue().getGpa());
        }
}

    // Helper class to store major and GPA
    static class StudentInfo implements Comparable<StudentInfo> {
        private String major;
        private double gpa;

        public StudentInfo(String major, double gpa) {
            this.major = major;
            this.gpa = gpa;
        }

        public String getMajor() {
            return major;
        }

        public double getGpa() {
            return gpa;
        }

        @Override
        // Let's make the natural ordering of this class based upon
        // the major of the student
        public int compareTo(StudentInfo other) {
            return this.major.compareTo(other.major);
        }
}

```
  
## TreeMap Natural Sorting  
  
```
public static void main(String[] args) {
        // Create a TreeMap and default to natural ordering
        // No Comparator is passed to constructor
        Map<String, Integer> treeMap = new TreeMap<>();
        treeMap.put("Charlie", 88);
        treeMap.put("Mireya", 95);
        treeMap.put("Suvesha", 90);
        treeMap.put("Ringtarih", 87);

        System.out.println("TreeMap (natural ordering based upon key (pre-defined natural ordering)):");
        for (Map.Entry<String, Integer> entry : treeMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }

```
  
## TreeMap Sort By A Key Class  
  
```
public static void main(String[] args) {
        // Create a TreeMap and have it orderd by the reverse of the
        // keys natural order
        Map<StudentInfo, String> treeMap = new TreeMap<>();
        treeMap.put(new StudentInfo("Math", 3.7), "Charlie");
        treeMap.put(new StudentInfo("Computer Science", 3.4), "Mireya");
        treeMap.put(new StudentInfo("Biology", 3.1), "Suvesha");
        treeMap.put(new StudentInfo("Geology", 4.0), "Ringtarih");

        System.out.println("\nSorted by natural ordering (by major):\n");
        for (Map.Entry<StudentInfo, String> entry : treeMap.entrySet()) {
            System.out.println("Key: Major:" + entry.getKey().getMajor() +
                    "\n    Key: GPA: " + entry.getKey().getGpa() +
                    "\n    Value: " + entry.getValue());
        }
    }

    // Helper class to store major and GPA
    static class StudentInfo implements Comparable<StudentInfo> {
        private String major;
        private double gpa;

        public StudentInfo(String major, double gpa) {
            this.major = major;
            this.gpa = gpa;
        }

        public String getMajor() {
            return major;
        }

        public double getGpa() {
            return gpa;
        }

        @Override
        // Let's make the natural ordering of this class based upon
        // the major of the student
        public int compareTo(StudentInfo other) {
            return this.major.compareTo(other.major);
        }
    }

```
  
## TreeMap Comparator Reverse  
  
```
public static void main(String[] args) {
        // Create a TreeMap and have it orderd by the reverse of the
        // keys natural order
        Map<String, Integer> treeMap = new TreeMap<>(Comparator.reverseOrder());
        treeMap.put("Charlie", 88);
        treeMap.put("Mireya", 95);
        treeMap.put("Suvesha", 90);
        treeMap.put("Ringtarih", 87);

        System.out.println("\nTreeMap with reversed of natural ordering (descending keys):");
        for (Map.Entry<String, Integer> entry : treeMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }

```
  
## Linked HashMap Sorted By Value  
  
```
public static void main(String[] args) {
        Map<String, Integer> linkedMap = new LinkedHashMap<>();
        linkedMap.put("Charlie", 88);
        linkedMap.put("Mireya", 95);
        linkedMap.put("Suvesha", 90);
        linkedMap.put("Ringtarih", 87);

        // Print the entries in their default insertion order
        System.out.println("\nLinkedHashMap is sorted by insertion order:");
        for (Map.Entry<String, Integer> entry : linkedMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }

        // Sort by values by converting creating a list of entry sets
        List<Map.Entry<String, Integer>> list = new ArrayList<>(linkedMap.entrySet());
        list.sort(Map.Entry.comparingByValue());

        // Print the entries sorted by their values
        System.out.println("\nSorted by value (from LinkedHashMap):");
        for (Map.Entry<String, Integer> entry : list) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }

```
  
## Linked HashMap Unsorted  
  
```
public static void main(String[] args) {
        Map<String, Integer> linkedMap = new LinkedHashMap<>();
        linkedMap.put("Charlie", 88);
        linkedMap.put("Mireya", 95);
        linkedMap.put("Suvesha", 90);
        linkedMap.put("Ringtarih", 87);

        System.out.println("\nLinkedHashMap is sorted by insertion order:");
        for (Map.Entry<String, Integer> entry : linkedMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }

```
  
## Linked HashMap Queue Comparison  
  
```
public static void main(String[] args) {
        System.out.println("\n=== LinkedHashMap Example ===");
        runLinkedHashMapExample();

        System.out.println("\n\n=== Queue Example ===");
        runQueueExample();
    }

    public static void runLinkedHashMapExample() {
        Map<String, Integer> linkedMap = new LinkedHashMap<>();
        linkedMap.put("Charlie", 88);
        linkedMap.put("Mireya", 95);
        linkedMap.put("Suvesha", 90);
        linkedMap.put("Ringtarih", 87);

        // Print the entries in their default insertion order
        System.out.println("\nLinkedHashMap is sorted by insertion order:");
        for (Map.Entry<String, Integer> entry : linkedMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }

        // Sort by values by converting creating a list of entry sets
        List<Map.Entry<String, Integer>> list = new ArrayList<>(linkedMap.entrySet());
        list.sort(Map.Entry.comparingByValue());

        // Print the entries sorted by their values
        System.out.println("\nSorted by value (from LinkedHashMap):");
        for (Map.Entry<String, Integer> entry : list) {
            System.out.println(entry.getKey() + ": " + entry.getValue());

        }
    }

    public static void runQueueExample() {
        Queue<NameAndScore> scoreQueue = new LinkedList<>();

        scoreQueue.add(new NameAndScore("Charlie", 88));
        scoreQueue.add(new NameAndScore("Mireya", 95));
        scoreQueue.add(new NameAndScore("Suvesha", 90));
        scoreQueue.add(new NameAndScore("Ringtarih", 87));

        System.out.println("\nOriginal (insertion order):");
        for (NameAndScore ns : scoreQueue) {
            System.out.println(ns);
        }

        // Sort by value
        List<NameAndScore> sortedList = new ArrayList<>(scoreQueue);
        sortedList.sort(Comparator.comparingInt(ns -> ns.score));

        System.out.println("\nSorted by value:");
        for (NameAndScore ns : sortedList) {
            System.out.println(ns);
        }
    }

    static class NameAndScore {
        String name;
        int score;

        NameAndScore(String name, int score) {
            this.name = name;
            this.score = score;
        }

        public String toString() {
            return name + ": " + score;
        }
    }

```
  
## Linked HashSet Comparison  
  
```
public static void main(String[] args) {
        Set<Person> linkedSet = new LinkedHashSet<>();
        linkedSet.add(new Person("Charlie", 88));
        linkedSet.add(new Person("Mireya", 95));
        linkedSet.add(new Person("Suvesha", 90));
        linkedSet.add(new Person("Ringtarih", 87));

        // Print in insertion order
        System.out.println("\nLinkedHashSet is sorted by insertion order:");
        for (Person person : linkedSet) {
            System.out.println(person.getName() + ": " + person.getScore());
        }

        // Prepare for sorting by converting to a list
        // Then compare by score (eg: value)
        List<Person> sortedList = new ArrayList<>(linkedSet);
        sortedList.sort(Comparator.comparingInt(Person::getScore));

        // Print sorted by score
        System.out.println("\nSorted by score (from LinkedHashSet):");
        for (Person person : sortedList) {
            System.out.println(person.getName() + ": " + person.getScore());
        }
    }

    static class Person {
        private String name;
        private int score;

        public Person(String name, int score) {
            this.name = name;
            this.score = score;
        }

        public String getName() {
            return name;
        }

        public void setName(String name) {
            this.name = name;
        }

        public int getScore() {
            return score;
        }

        public void setScore(int score) {
            this.score = score;
        }

        // equals() and hashCode() are overridden to ensure uniqueness in the
        // LinkedHashSet is based on the name field.
        // This can be tweaked based upon other criteria.
        // If two Person objects have the same name but different scores, the second one
        // will not be added to the LinkedHashSet.

        @Override
        public boolean equals(Object o) {
            if (this == o)
                return true;
            if (!(o instanceof Person))
                return false;
            Person person = (Person) o;
            return Objects.equals(name, person.name);
        }

        @Override
        public int hashCode() {
            return Objects.hash(name);
        }
    }

```
  
  
