# Final Exam Summary  
  
## Java Collections  
  
### Types:  
* **Queue**  
    * **BlockingQueue** - Interface extending Queue; supports thread-safe operations that block when queue is empty/full.  
    * **PriorityQueue** - Queue where elements are ordered based on priority (natural order or comparator).  
    * **ArrayBlockingQueue** - Bounded, array-based blocking queue that is thread-safe.  
    * **SynchronousQueue** - Queue with no internal capacity; each insert waits for a remove, and vice versa.  
* **List**  
    * **ArrayList** - Resizable array implementation of the List interface.  
    * **LinkedList** - Doubly linked list implementation of the List and Deque interfaces.  
    * **Stack** - Last-in-first-out (LIFO) stack built on top of Vector.  
    * **Vector** - Resizable array similar to ArrayList but synchronized (thread-safe).  
* **Set**  
    * **HashSet** - Hash table-backed set with no ordering.  
    * **TreeSet** - Red-Black tree-backed set with sorted (natural) ordering.  
    * **LinkedHashSet** - HashSet with predictable insertion order.  
    * **EnumSet** - Highly efficient Set for enum types only.  
* **Map**  
    * **HashMap** - Hash table-backed map with no ordering.  
    * **TreeMap** - Red-Black tree-backed map with keys in sorted (**natural**) order, **==in exam==**.  
    * **LinkedHashMap** - HashMap with predictable insertion order.  
  
> ***Amortized time is the average time per operation, accounting for occasional expensive operations.***  
  

| Collection | Order | Worst Access Time Complexity | Average Access Time Complexity | Space Complexity |
| ------------------ | -------------------------------- | ---------------------------- | ------------------------------ | -------------------- |
| Queue | None | O(1) enqueue/dequeue | O(1) enqueue/dequeue | O(n) |
| BlockingQueue | None | O(1) enqueue/dequeue | O(1) enqueue/dequeue | O(n) |
| PriorityQueue | Natural (heap order) | O(log n) enqueue/dequeue | O(log n) enqueue/dequeue | O(n) |
| ArrayBlockingQueue | Insertion order | O(1) enqueue/dequeue | O(1) enqueue/dequeue | O(n) |
| SynchronousQueue | No storage (handoff) | O(1) handoff | O(1) handoff | O(1) |
| ArrayList | Insertion order | O(n) add worst (resize) | O(1) amortized add | O(n) |
| LinkedList | Insertion order | O(1) add/remove at ends | O(1) add/remove at ends | O(n) |
| Stack | LIFO order | O(1) push/pop | O(1) push/pop | O(n) |
| Vector | Insertion order | O(n) add worst (resize) | O(1) amortized add | O(n) |
| HashSet | None | O(n) contains/add worst | O(1) contains/add | O(n) |
| TreeSet | Natural order (sorted) | O(log n) add/contains | O(log n) add/contains | O(n) |
| LinkedHashSet | Insertion order | O(1) add/contains | O(1) add/contains | O(n) |
| EnumSet | Natural order (enum declaration) | O(1) add/contains | O(1) add/contains | O(1) to O(n) (small) |
| HashMap | None | O(n) get/put worst | O(1) get/put | O(n) |
| TreeMap | Natural order (sorted keys) | O(log n) get/put | O(log n) get/put | O(n) |
| LinkedHashMap | Insertion order | O(1) get/put | O(1) get/put | O(n) |
  
  
### **Hash Table**  
- **Stores key-value pairs** using a **hash function** to compute an index into an array.  
- **Average-case insertion/search/deletion time is O(1)** if the hashmap function distributes keys well.  
- **Worst-case time is O(n)** if all keys hash to the same index (e.g., poor hash function or high load factor).  
- **Collisions** (multiple keys mapping to the same index) are handled by:  
    - **Chaining**: each array index holds a list (or another structure) of entries.  
    - **Open Addressing**: finds the next available slot (e.g., linear probing, quadratic probing).  
    - **In Java**:  
        - **HashTable** handles collisions using **linked lists**.  
        - **HashMap** (Java 8+) uses **linked lists**, but switches to **binary trees** in a bucket when collisions exceed a threshold (for better worst-case performance)  
- **Rehashing occurs when the load factor is exceeded** (too many entries), requiring resizing and reinserting all entries – this takes O(n) time.  
- **Memory usage is O(n)**: for the array and extra structures like linked lists or probe sequences.  
    - **Large hash tables are sparsely populated** to reduce collisions and optimize performance.  
- Hash Tables **don’t maintain order** – key order is typically unpredictable, so **isn’t directly sortable**.  
- **Thread-unsafe by default** – synchronization needed for multi-threaded environments.  
  
### **HashMap**  
1. **Average-case insert time:**  
    * **O(1)** – Direct hashing with low collisions.  
2. **Worst-case insert time (without tree):**  
    * **O(n)** – All keys hash to same bucket, stored as a long linked list.  
3. **Worst-case insert time (with tree):**  
    * **O(log n)** – Java 8+ changes linked list to a **binary tree** if a bucket gets too full, so searching/inserting in that bucket is faster.  
4. **Rehashing time (when capacity exceeds load factor):**  
    * **O(n)** – All elements are rehashed and copied into a new array.  
5. **Memory usage:**  
    * **O(n)** – Grows with number of entries (array + nodes + optional trees).  
6. **Java uses chaining, not linear probing:**  
    * Collisions go into a linked list (or tree), not to the next open bucket like in linear probing.  
  
> ***Note:**** A Map.Entry object is a data structure with a key-value pair.*  
###   
```
// Print and Sort HashMap
Map<String, Integer> scores = new HashMap<>();
scores.put("Charlie", 88);
scores.put("Mireya", 95);
scores.put("Suvesha", 90);
scores.put("Ringtarih", 87);

// Convert map to an iterable entry set and print
for (Map.Entry<String, Integer> entry : scores.entrySet()) {
    System.out.println(entry.getKey() + " = " + entry.getValue());
}

// Convert entry set to list for sorting by key
List<Map.Entry<String, Integer>> entryList = new ArrayList<>(scores.entrySet());
entryList.sort(Map.Entry.comparingByKey());

// Print list of map entries
for (Map.Entry<String, Integer> entry : entryList) {
    System.out.println(entry.getKey() + ": " + entry.getValue());
}

// Convert entry set to list for sorting by value
List<Map.Entry<String, Integer>> entryList2 = new ArrayList<>(scores.entrySet());
entryList2.sort(Map.Entry.comparingByValue());

```
  
```
// Sort and Print HashMap using Natural Order
entryList.sort(Map.Entry.comparingByValue());  // Uses StudentInfo.compareTo()

for (Map.Entry<String, StudentInfo> entry : entryList) {
    System.out.println(entry.getKey() + " -> " + entry.getValue().getMajor());
}

// StudentInfo class
static class StudentInfo implements Comparable<StudentInfo> {
    private String major;
    private double gpa;

    public StudentInfo(String major, double gpa) {
        this.major = major;
        this.gpa = gpa;
    }

    public String getMajor() { return major; }
    public double getGpa() { return gpa; }

    @Override
    public int compareTo(StudentInfo other) {
        return this.major.compareTo(other.major);
    }
}

```
  
```
// Sort and Print HashMap using Comparator
Map<String, StudentInfo> studentMap = new HashMap<>();
studentMap.put("Charlie", new StudentInfo("Math", 3.7));
studentMap.put("Mireya", new StudentInfo("CS", 3.4));
studentMap.put("Suvesha", new StudentInfo("Biology", 3.1));
studentMap.put("Ringtarih", new StudentInfo("Geology", 4.0));

List<Map.Entry<String, StudentInfo>> entryList = new ArrayList<>(studentMap.entrySet());
entryList.sort(Map.Entry.comparingByValue(Comparator.comparingDouble(StudentInfo::getGpa)));

for (Map.Entry<String, StudentInfo> entry : entryList) {
    System.out.println(entry.getKey() + " -> " + entry.getValue().getMajor() + ", GPA: " + entry.getValue().getGpa());
}

```
  
> ***Note:**** Instead of directly using map.entrySet() in a loop or constructor, you can first **store the entry set in a Set<Map.Entry<K, V>> variable**.*  
  
```
Set<Map.Entry<String, Integer>> entrySet = scores.entrySet();
List<Map.Entry<String, Integer>> entryList = new ArrayList<>(entrySet);

```
###   
### TreeMap  
  
```
// Default Natural Ordering of Keys
Map<String, Integer> treeMap = new TreeMap<>();
treeMap.put("Charlie", 88);
treeMap.put("Mireya", 95);
treeMap.put("Suvesha", 90);
treeMap.put("Ringtarih", 87);

for (Map.Entry<String, Integer> entry : treeMap.entrySet()) {
    System.out.println(entry.getKey() + ": " + entry.getValue());
}

```
  
```
// Natural Ordering of Custom Key Class
Map<StudentInfo, String> treeMap = new TreeMap<>();
treeMap.put(new StudentInfo("Math", 3.7), "Charlie");
treeMap.put(new StudentInfo("CS", 3.4), "Mireya");
treeMap.put(new StudentInfo("Bio", 3.1), "Suvesha");
treeMap.put(new StudentInfo("Geo", 4.0), "Ringtarih");

for (Map.Entry<StudentInfo, String> entry : treeMap.entrySet()) {
    System.out.println(entry.getKey().getMajor() + " -> " + entry.getValue());
}

// StudentInfo class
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
    public int compareTo(StudentInfo other) {
        return this.major.compareTo(other.major);
    }
}

```
  
```
// Reverse Natural Ordering of Keys 
Map<String, Integer> reversedMap = new TreeMap<>(Comparator.reverseOrder());
reversedMap.put("Charlie", 88);
reversedMap.put("Mireya", 95);
reversedMap.put("Suvesha", 90);
reversedMap.put("Ringtarih", 87);

for (Map.Entry<String, Integer> entry : reversedMap.entrySet()) {
    System.out.println(entry.getKey() + ": " + entry.getValue());
}

```
  
### LinkedHashMap  
```
// Print and Sort Linked HashMap
LinkedHashMap<String, Integer> linkedMap = new LinkedHashMap<>();
linkedMap.put("Charlie", 88);
linkedMap.put("Mireya", 95);
linkedMap.put("Suvesha", 90);
linkedMap.put("Ringtarih", 87);

// Print in insertion order
for (Person person : linkedMap.entrySet()) {
    System.out.println(person.getKey() + ": " + person.getValue());
}

// Convert to list and sort by value
List<Map.Entry<String, Integer>> sortedList = new ArrayList<>(linkedMap.entrySet());
sortedList.sort(Map.Entry.comparingByValue());

// Convert map to an iterable entry set and print
for (Map.Entry<String, Integer> entry : linkedMap.entrySet()) {
    System.out.println(entry.getKey() + " = " + entry.getValue());
}

```
  
> ***LinkedHashMap ****maintains insertion order of key-value pairs for fast lookup, while **Queue** maintains insertion order of elements for FIFO processing without key-based access.*  
  
**Linked HashSet**  
```
// Print and Sort HashSet
Set<Person> linkedSet = new LinkedHashSet<>();
linkedSet.add(new Person("Charlie", 88));
linkedSet.add(new Person("Mireya", 95));
linkedSet.add(new Person("Suvesha", 90));
linkedSet.add(new Person("Ringtarih", 87));

// Print in insertion order
for (Person person : linkedSet) {    // No .entrySet() like in maps
    System.out.println(person.getName() + ": " + person.getScore());
}

// Convert set to list for sorting
List<Person> sortedList = new ArrayList<>(linkedSet);    // No .entrySet() like in maps

// Sort in reverse natural order

```
```
sortedList.sort(Comparator.comparingInt(Person::getScore));

```
```

// Print sorted list
for (Person person : list) {
    System.out.println(person.getName() + ": " + person.getScore());
}

```
  
**Thread Safety:**  
* **Thread-safe**: Safe to use in multi-threaded programs without extra locking.  
* **Not thread-safe**: You must manually add locks or use safer alternative  
  

| Category | Thread-Safe Collections | Not Thread-Safe Collections |
| -------- | ----------------------------------- | --------------------------------------------------------- |
| Queue | ArrayBlockingQueue
SynchronousQueue | Queue (interface)
BlockingQueue (interface)
PriorityQueue |
| List | Stack (built on Vector)
Vector | ArrayList
LinkedList |
| Set | (None in this list) | HashSet
TreeSet
LinkedHashSet
EnumSet |
| Map | (None in this list) | HashMap
TreeMap
LinkedHashMap |
  
  
### Extra Info:  
- **Integer and String have a ==natural ordering==**:   
    - Integer is ordered numerically (ascending).  
    - String is ordered lexicographically (dictionary order).  
  
```
// Sorting in reverse natural order
Map<Integer, String> map = new HashMap<>();
map.put(5, "Five");
map.put(2, "Two");
map.put(8, "Eight");
map.put(1, "One");
map.put(3, "Three");

// Convert map entries to a list
List<Map.Entry<Integer, String>> entries = new ArrayList<>(map.entrySet());

// Sort entries by key in reverse natural order
entries.sort(Map.Entry.comparingByKey(Comparator.reverseOrder()));

```
  
```
// Passing custom comparator in constructor 
TreeSet<Integer> descendingSet = new TreeSet<>(Comparator.reverseOrder());
descendingSet.add(10);
descendingSet.add(5);
descendingSet.add(20);
System.out.println(descendingSet); // [20, 10, 5]

```
  
  
## Comparison and Sorting  
  
### **Comparable**  
> ***==Functional interface used to define a natural ordering.==***  
  
* **Key Points:**  
    * You **implement Comparable** in your class.  
    * It forces you to write a compareTo() method inside your class.  
```
public int compareTo(Student other)

```
  
* **compareTo():**  
    * Compares **this** object with **another** object of the same type.  
    * **Returns an int, ==in exam==**:  
        * 0 → equal  
        * < 0 → this comes before other  
        * > 0 → this comes after other  
    * You **switch ascending vs descending** by switching **this** and **other** in the compareTo().  
  
* **Sorting in main():**  
    * students.sort(null);   
        * **null** tells Java to use **natural order** from compareTo().  
        * Used for ArrayList of objects  
    * Collections.sort(students);  
        * Uses merge sort so average big O is **n log n**   
        * Used for ArrayList of objects  
    * Arrays.sort(array);  
        * **Fastest** when you know the size at compile time.  
        * Uses quick sort so average big O is **n log n**  
        * Used for Array of objects   
##   
* **Example (sorting by String name naturally):**  
```
class Student implements Comparable<Student> {
    private String name;
    private double gpa;

    public Student(String name, double gpa) {
        this.name = name;
        this.gpa = gpa;
    }

    public String getName() {
        return name;
    }

    public double getGpa() {
        return gpa;
    }

    @Override
    public int compareTo(Student other) {
        return this.name.compareTo(other.name); // Natural alphabetical order
        // or use: return Double.compare(this.gpa, other.gpa);
    }
}

```
  
* **In main():**  
```
List<Student> studentsList = new ArrayList<>();
Student[] students = new Student[] {
    new Student("Alice", 3.8),
    new Student("Bob", 3.5),
    new Student("Charlie", 3.9)
}; 

```
```

studentsList.sort(null);              // Use natural order (compareTo)

```
```
Collections.sort(studentsList);       // Same thing
Arrays.sort(students);                // Faster for fixed-size arrays
Arrays.sort(students).reversed;       // Descending natural order

```
##   
### **Comparator**  
> ***==Functional interface (has only one abstract method compare()) but has default methods like reversed().==***  
  
- **Key points:**  
    * It is used to create **custom ordering** without changing the original class.  
    * Signature:  
```
public int compare(Student s1, Student s2)

```
  
- **compare():**  
    * **Returns an int, ==in exam==**:  
        * 0 → s1 and s2 are equal  
        * < 0 → s1 comes before s2  
        * > 0 → s1 comes after s2  
    * You **switch ascending vs descending** by flipping the order of arguments inside compare().  
  
- **Comparator.comparing():**  
    * Helper method that lets you pass a method like getGpa directly.  
    * Comparator.comparing().reversed() flips ascending to descending automatically.  
##   
- **Example (sorting by GPA ascending and descending):**  
```
class StudentGpaComparatorAscending implements Comparator<Student> {
    @Override
    public int compare(Student s1, Student s2) {
        return Double.compare(s1.getGpa(), s2.getGpa()); // Ascending order
        // or use: return this.name.compareTo(other.name);
    }
}

class StudentGpaComparatorDescending implements Comparator<Student> {
    @Override
    public int compare(Student s1, Student s2) {
        return Double.compare(s2.getGpa(), s1.getGpa()); // Descending order
        // or use: return this.name.compareTo(other.name);
    }
}

```
  
- **In main():**  
```
// Using Custom Comparator classes 

```
```
Arrays.sort(students, new StudentGpaComparatorAscending());
Arrays.sort(students, new StudentGpaComparatorDescending());

```
```

studentsList.sort(new StudentGpaComparatorAscending());
studentsList.sort(new StudentGpaComparatorDescending());

// OR shorter way using method reference:

```
```
Arrays.sort(students, Comparator.comparing(Student::getGpa));     // Ascending
Arrays.sort(students, Comparator.comparing(Student::getGpa).reversed());  // Descending

```
```

studentsList.sort(Comparator.comparing(Student::getGpa));
studentsList.sort(Comparator.comparing(Student::getGpa).reversed());

// OR another way using a .comparing/comparingDouble/comparingInt:
Arrays.sort(students, Comparator.comparingDouble(s -> s.getGpa()));
Arrays.sort(students, Comparator.comparingDouble(s -> s.getGpa()).reversed());

studentsList.sort(Comparator.comparingDouble(s -> s.getGpa()));
studentsList.sort(Comparator.comparingDouble(s -> s.getGpa()).reversed());

// OR another way using a lambda expression:
Arrays.sort(students, (s1, s2) -> Double.compare(s1.getGpa(), s2.getGpa()));
Arrays.sort(students, (s1, s2) -> Double.compare(s2.getGpa(), s1.getGpa()));

studentsList.sort((s1, s2) -> Double.compare(s1.getGpa(), s2.getGpa()));
studentsList.sort((s1, s2) -> Double.compare(s2.getGpa(), s1.getGpa()));

```
  
**Project 4 Task 2:**  
```
// In main
Comparator<Double> comp = new Comparator<Double>() {
   public int compare(Double d1, Double d2) {
      panel.setValues(values, d1, d2);           // UI change, bad design
      try {
         Thread.sleep(DELAY);
      } catch (InterruptedException exception) {
         Thread.currentThread().interrupt();
      }
      return (d1).compareTo(d2);
   }
};

...

Runnable r1 = new MergeSorter(values, 0, quart, comp);

// In MergeSorter class
public static void merge(Double[] givenArray,
   int from, int mid, int to, Comparator<Double> comp) {
   ...  
   while (i1 <= mid && i2 <= to) {
      if (comp.compare(givenArray[i1], givenArray[i2]) < 0) {
         tempArray[j] = givenArray[i1];
         i1++;
      } else {
         tempArray[j] = givenArray[i2];
         i2++;
      }
      j++;
   }
   ...
}

```
  
## Generics  
  
### **Type Parameters**:  
* A placeholder for a type that will be provided when creating instances or calling methods.  
  
```
class Box<T> {
    private T value;  // T is a type variable

    public void set(T value) {
        this.value = value;
    }

    public T get() {
        return value;
    }
}

public class GenericExample {
    public static void main(String[] args) {
        Box<Integer> intBox = new Box<>();
        intBox.set(10); // Integer type is passed here
        System.out.println(intBox.get()); // Output: 10

        Box<String> strBox = new Box<>();
        strBox.set("Hello");
        System.out.println(strBox.get()); // Output: Hello
    }
}

```
  
### **Generic Classes**:  
* Allows you to define a class that can operate on objects of various types while providing type safety.  
  
```
class Pair<K, V> {  // K and V are type parameters
    private K key;
    private V value;

    public Pair(K key, V value) {
        this.key = key;
        this.value = value;
    }

    public K getKey() {
        return key;
    }

    public V getValue() {
        return value;
    }
}

public class GenericPairExample {
    public static void main(String[] args) {
        Pair<String, Integer> pair = new Pair<>("Age", 30);
        System.out.println(pair.getKey() + ": " + pair.getValue()); // Output: Age: 30
    }
}

```
  
### **? Operator (Wildcard)**  
* Used to represent an unknown type in generics.   
* When you want to specify a method that works with a group of related types, but you don’t care about the specific type.  
* **Upper Bound Wildcard (? extends T)**:  
    * The **upper-bounded wildcard** allows you to specify that the type must be a subtype of a given type.  
  
```
public static void printNumbers(List<? extends Number> numbers) {
    for (Number num : numbers) {
        System.out.println(num);
    }
}

public class WildcardExample {
    public static void main(String[] args) {
        List<Integer> integers = List.of(1, 2, 3);
        List<Double> doubles = List.of(1.1, 2.2, 3.3);
        
        printNumbers(integers);  // Works with Integer
        printNumbers(doubles);   // Works with Double
    }
}

```
  
* **Lower Bound Wildcard (? super T)**:  
    * The **lower-bounded wildcard** allows you to specify that the type must be a supertype of a given type.  
  
```
public static void addNumbers(List<? super Integer> list) {
    list.add(10); // Works because Integer is a subtype of Number
}

public class WildcardExample {
    public static void main(String[] args) {
        List<Number> numberList = new ArrayList<>();
        addNumbers(numberList);  // Works, because Number is a supertype of Integer
    }
}

```
  
  
## Enumerations  
> ***==Special class to define a set of predefined and unchangeable values for a variable.==***  
  
```
enum Day {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY;
}
    
public class EnumExample {
    public static void main(String[] args) {
        Day today = Day.MONDAY;
    
        switch (today) {
            case MONDAY:
                System.out.println("Start of the work week!");
                break;
            case FRIDAY:
                System.out.println("Almost weekend!");
                break;
            default:
                System.out.println("Keep working!");
        }
    }
}

```
  
> ***==Note:==****== Like constants (final data type) the values for enums are in all caps.==*  
  
##   
## JUnit Tests  
  
### **@BeforeAll**  
* Runs **once** before all test methods.  
* Useful for setting up expensive resources (like database connections).  
* Must be a static method.  
  
### **@BeforeEach**  
* Runs **before each individual** test method.  
* Useful for resetting variables or setting up fresh data for every test.  
  
```
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

class CalculatorTest {

    private static CalculatorActions calculator;
    private int testCounter;

    @BeforeAll
    static void setupAll() {
        calculator = new CalculatorActions(); // Runs once
    }

    @BeforeEach
    void setupEach() {
        testCounter = 0; // Runs before every test
    }

    @Test
    void testAddition() {
        testCounter += calculator.add(3, 2);
        assertEquals(5, testCounter);
    }

    @Test
    void testDivideByZero() {
        // Assert that IllegalArgumentException is thrown when dividing by zero
        assertThrows(IllegalArgumentException.class, () -> calculator.divide(10, 0));
    }
}

```
  
##   
## **Multithreadin**g  
  
### **Performance Concepts**  
* **Throughput**  
    * Total amount of work done in a given time.  
    * Example: How many tasks/requests a server can complete per second.  
* **Response Time**  
    * Time taken to respond to a single request.  
    * Example: How long it takes for a webpage to load after you click.  
  
> ***==A system can have high throughput but poor response time if it handles many tasks slowly. Optimal designs aim to balance both.==***  
  
### **Concurrency vs Parallelism**  
* **Concurrency**  
    * Multiple tasks make progress **at the same time**, but **not necessarily simultaneously**.  
    * Threads may take turns using the CPU (time-slicing).  
* **Parallelism**  
    * Multiple tasks execute **simultaneously** on multiple cores/processors.  
    * True parallel execution.  
  
> ***==Java supports concurrency by default with threads, and parallelism when run on multicore systems.==***  
  
### **Thread Basics**  
* **Thread**  
    * A thread is a lightweight unit of execution. Java programs can run multiple threads to perform tasks concurrently or in parallel.  
* **Runnable Interface**  
    * Represents a task meant to be executed by a thread. Must implement run() method.  
        * **public void run() ==in exam==**  
            * The method that defines the thread’s behavior and runs when thread.start() is called.  
    * A runnable instance is passed into **thread class** instance to **create** a thread which handles the desired task.  
    * Example:  
```
    class MyTask implements Runnable {
        public void run() {
            // Task logic here
        }
    }

```
  
### **Synchronization**  
* **synchronized Keyword**  
    * Prevents multiple threads from executing critical code simultaneously.  
    * Adds **implicit locks** automatically.  
    * Ensures only one thread can hold the lock on an object at a time.   
    * Controls which thread can access a specific section of code at a time**.**  
* **start()** is a synchronized method that creates and asks the OS to schedule the thread for execution; it does not run immediately, **==in exam==**.  
* **join()** is a synchronized method that makes the current thread wait until the specified thread finishes.  
    * Once a thread completes, it **cannot be restarted or resumed**.  
    * After join(), the thread’s memory is **terminated and cleaned up**.  
* Example:  
```
    public synchronized void increment() {
        count++;
    }

```
  
### **Race Conditions & Thread Sleep**  
* **Race Condition**  
    * Happens when multiple threads access and modify shared data without coordination.  
    * Leads to unpredictable or incorrect outcomes.  
* **Causes**  
    * Threads may **go to sleep** or be paused randomly. This results in corrupted data being read.  
    * Each thread may use a **local cache/copy**, so shared variables might appear outdated in the debugger, **==in exam==**.  
    * The **shared/global copy updates** only when the thread resumes.  
* **Thread.sleep()**  
    * Temporarily pauses a thread.   
    * Useful for controlling execution order or simulating delays.   
    * Necessary as there are **limited threads** available to the compiler.  
    * Can cause **crashes** or deadlocks if not handled correctly.  
  
### **==Project 4 Task 1 ==**  
* Uses** Bounded Queue **with** Manual Thread Coordination **to fix race conditions**.**  
* **Race condition: **  
    * The while() loop checks isFull() then enters the body to add but the thread could be paused by the OS and the other thread could fill up the queue.  
    * Initially the Thread.sleep() was called outside the while() loop in the Consumer thread and it messed up the elements_not_yet_read variable.  
* **==In exam==**, “Buenos Dias” prints before “Hello World” because the OS scheduler ran the “Buenos Dias” thread first.  
* When the queue fills up, the producer thread goes to sleep until the consumer reads an element, which can make the queue appear empty (or “disappear”) while it’s blocking.  
  
### **Bounded Queue**  
* A **bounded queue** has a **fixed capacity**.  
* It’s commonly used in **producer-consumer problems** to:  
    * Prevent unbounded memory growth.  
    * Force producers to wait when full.  
    * Force consumers to wait when empty.  
* The **producers** and **consumers** write and read respective using the **cache** (very fast memory).  
  
### **Manual Thread Coordination (Less Preferred)**  
* **wait() and notifyAll()**  
    * wait() releases a lock to an object so other objects can access it while the current thread has to wait, **==in exam==**.  
        * Sleep pauses a thread for a set time or until **Thread.resume()**, while **wait()** pauses the current thread until it is notified because it is trying to access an object, **==in exam==**.  
    * notifyAll() wakes up all threads waiting on the same object, **==in exam==**.  
    * Useful to fix race conditions, but tricky and error-prone.  
    * Works better with small chunks of objects to maintain flow.  
  
### **BlockingQueue — Fixes Race Conditions**  
* A **BlockingQueue** is a **thread-safe bounded queue**.  
* Solves race conditions in producer-consumer setups **without manual synchronization**.  
* Automatically blocks:  
    * put() if the queue is full.  
    * take() if the queue is empty.  
* No need for wait()/notifyAll().  
* Example:  
```
BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(5);
queue.put(1);        // waits if full
int item = queue.take(); // waits if empty

```
  
### **Java Collections**  
* **HashTable**  
    * **Synchronized** — thread-safe by default, **==in exam==**.  
    * Uses **linked lists** for handling collisions.  
* **HashMap**  
    * **Not synchronized** — use Collections.synchronizedMap() or ConcurrentHashMap if needed.  
    * Uses **binary trees** for collision resolution when bucket size exceeds a threshold.  
* **HashSet**  
    * **Not synchronized**, **==in exam==**.  
    * Internally backed by a HashMap.  
  
  
## Recursion  
> ***==Recursion is when a method calls itself to solve smaller instances of a problem.==***  
  
### **Base Case**:  
* Always check for a **base case first** to stop infinite recursion.  
* (e.g., if (n == 0) return 1; in factorial)  
  
### **Debugger**:  
* **→factorial() = 1** is seen in variables because that’s the value being **returned** at the base case.  
* Each recursive call is **pushed** onto the **call stack**.   
* **==In exam==**, **call stack shows line numbers** like **28:1** (right of each stack frame) meaning line 28 triggered recursion.  
* If recursion just **returns without calculations**, the compiler **quickly collapses** frames and moves to the top when doing a single step in the debugger.  
  
### **Recursive Algorithms Can Be Parallelized**:  
* Especially in problems like **Towers of Hanoi**, **merge sort**, etc.  
* In Towers of Hanoi, **two solve() calls** could be **run on synchronized threads**.  
  
### **==Project 4 Task 2== - Merge Sort Behavior**:  
* **==In exam==**, **right half** of merge might look **unchanged** because the **debugger pauses** before it finishes merging.  
  
### **Time Complexity**:  
* Recursion usually has **O(n)** space complexity because of **n stack frames** (for n recursive calls).  
* Time complexity depends on the problem:  
    * **Factorial recursion**: O(n)  
    * **Merge Sort recursion**: O(n log n)  
  
### **==In exam== - Example (Factorial using Recursion)**:  
```
int factorial(int n) {
    if (n == 0) return 1; // Base case
    return n * factorial(n - 1); // Recursive call
}

```
  
```
    // In main:
    System.out.println(factorial(5)); // Output: 120

```
  
![Image](Attachments/IMG_9957.jpeg)  
###   
### Tower of Hanoi  
* n is the number of disks.  
* Moves n-1 disks to auxiliary, moves the largest disk to destination, then moves n-1 disks from auxiliary to destination.  
* **Two solveHanoi recursive calls**: one before moving the biggest disk, one after.  
* **Parallelization idea**:  
    * Both solveHanoi(n-1, ...) calls could theoretically be **run on synchronized threads** to speed up solving if n is large.  
  
```
void solveHanoi(int n, char source, char auxiliary, char destination) {
    if (n == 1) {
        System.out.println("Move disk 1 from " + source + " to " + destination);
        return;
    }
    solveHanoi(n - 1, source, destination, auxiliary); // First recursive call
    System.out.println("Move disk " + n + " from " + source + " to " + destination);
    solveHanoi(n - 1, auxiliary, source, destination); // Second recursive call
}

```
  
```
    // In main:
    solveHanoi(3, 'A', 'B', 'C');

```
  
  
## Dynamic Programming  
> *==Solves problems by **breaking them into smaller subproblems** and **saving results** to avoid duplicate work.==*  
  
### **Key Points**:  
* DP often **uses recursion** internally.  
* **Big-O complexity** is typically **exponential** without memoization.  
* **Memoization** improves efficiency by **caching** results of subproblems.  
  
### **Memoization** (Top-Down Approach):  
* Store computed results in a **Map**, **Array**, or **TreeMap**   
    * A static TreeMap has **natural ordering** **==in exam==**  
* Saved values **prevent repeated computation**, reduce **stack calls** and improve **runtime** significantly.  
* Example: Saving results across **program runs** by writing to a **file**.  
  
**Example (Simple Fibonacci with Memoization)**:  
```
    Map<Integer, Integer> memo = new HashMap<>();
    
    int fib(int n) {
        if (n <= 1) return n;
        if (memo.containsKey(n)) return memo.get(n);
        int result = fib(n - 1) + fib(n - 2);
        memo.put(n, result);
        return result;
    }

```
  
**Saving to a File** (if frequently restarting program):  
```
    // Pseudocode: after computing
    Files.write(Path.of("memo.txt"), memo.toString().getBytes());

```
  
**Without Memoization**:  
```
    int fib(int n) {
        if (n <= 1) return n;
        return fib(n - 1) + fib(n - 2);
    }
    // This has O(2^n) time complexity (exponential).

```
  
### **Common DP Techniques**:  
* **Top-Down with Memoization** (recursive + caching)  
* **Bottom-Up with Tabulation** (build table iteratively)  
