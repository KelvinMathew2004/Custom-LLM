# Mid Term Summary  
  
  
## **VSCode & IDE**  
* Classes are green by default in VSCode  
* If the class is **==not explicitly declared==**, it is interpreted as a **==static class==** by default.  
  
```
public class MyClass {
    void sayHello() {
        System.out.println("Hello");
    }

    public static void main(String[] args) {
        MyClass.sayHello();  // Calling static method without an object
    }
}

```
  
  
## **Debugging & Call Stack**  
* **==Breakpoint:==** pauses the execution of the program at a specific line of code (🔴)  
* There are icons that can be used for debugging that may appear in **==exam==**.   
    * **Pause**: Pauses the running program to inspect its state  
    * **Step Over**: Executes the current line but skips over any function calls  
    * **Step Into**: Jumps into the function called on the current line and debugs inside it  
    * **Step Out**: Exits the current function and goes back to the calling function  
    * **Restart**: Restarts the debugging session from the beginning  
    * **Stop**: Stops the debugging session and terminates the program.  
  
![Image](Attachments/IMG_9675.png)  
  
* **==Call Stack:==** keeps track of all active function calls.   
    * This may appear in the **==exam==**.  
    * The function call at the top of the stack is the recent one and the one at the bottom is the origin for all the function calls.  
    * The top left menu could be used to track the variables and exceptions at that particular line of a function call.  
    * The line number is mentioned to the right of each function call.  
  
![Image](Attachments/IMG_9676.png)  
  
* **==Stack Trace:==** System output when an error or exception takes place  
    * Exception along with the **==stack frames==** showing the sequence of function calls leading to the error.  
    * **Exceptions vs Errors:** Exceptions are recoverable using **==try-catch==** blocks unlike errors that will terminate the program.  
  
```
Exception in thread "main" java.lang.RuntimeException: Something went wrong!
    at Example.methodB(Example.java:9)
    at Example.methodA(Example.java:5)
    at Example.main(Example.java:3)

```
  
* **==Space invaders:==** The timer updates the game and can be navigated using the debugger.   
    * The Watch menu can be used to keep track of a particular condition that was used to set the breakpoint.  
    * Log breakpoints can be used as an alternative to print statements.   
  
![Image](Attachments/Image.heic)  
  
##   
## **Git & Version Control**  
* **Import**: Brings an external repository into Bitbucket. This is a copy. Could be asked in **==exam==**.  
* **Clone**: Copies a Bitbucket repository to your local machine for local work.  
* **Staging area:** a temporary area where changes are stored before committing them in git  
* **git push**: Uploads local commits to a remote repository, updating it with your changes.  
* **git pull:** Fetches and merges changes from a remote repository to your local repository.  
* **Branches: **To create and test new features or bug fixes without affecting the main code base.  
* **Drop Commit**: Removes a commit from history, effectively "deleting" it.  
* **Revert Commit**: Creates a new commit that undoes the changes of a previous commit, without modifying history.  
  
![Reverting](Attachments/IMG_9679.jpeg)  
  
  
  
## **Java & Programming Concepts**  
  
* **==Encapsulation==: **hiding an object’s internal state and requiring all interaction to be performed through its methods. It protects data by restricting access.  
* **==Inheritance==: **a new class (child) acquires properties and behaviors (methods) from an existing class (parent), promoting code reuse  
* **==Abstraction==: **hiding complex implementation details and showing only the essential features of an object. It helps in simplifying the design by focusing on high-level functionalities  
* **==Polymorphism==**: Method overloading through function headers or overriding.   
* **==this:==** current instance of a class  
* **==super:==** superclass (parent class) of the current object  
  
```
class TestSuper {
   int x = 120;
}

class TestSuperl extends TestSuper {
   int x = 180;
   void display() {
      System.out.println("Value of x variable" + super.x);
   }

class TestMain {
   public static void main(String[] args) {
      TestSuper1 testSuper1 = new TestSuper1();
      testSuper1.display();
   }
}

```
  
```
public class TestChild extends TestParent {
   TestChild (){
      super();    // Calls parent constructor 
      System.out.println("Child class Constructor"):
}

```
  
* **==Protected:==** allows a class’s members to be accessible within the same package or by subclasses  
  
```
class Parent {
    protected int value = 10;
}

class Child extends Parent {
    void printValue() {
        System.out.println(value);  // Accessing protected variable
    }
}

```
  
* **==Static==**: makes a variable or method belong to the class rather than instances of the class. It is shared by all objects of that class. Static methods can be called without instantiating a child.  
  
```
class TestClass {
    static int count = 0;  // Static variable

    static void incrementCount() {  // Static method
        count++;
    }

    public static void main(String[] args) {
        TestClass.incrementCount();  // Calling static method without an instance
        System.out.println("Count: " + TestClass.count);  // Accessing static variable
    }
}

```
  
* **==Lambda expressions:==** shorthand way to write instances of functional interfaces (interfaces with a single abstract method) using a concise syntax  
  
```
interface MathOperation {
    int operation(int a, int b);
}

public class Main {
    public static void main(String[] args) {
        MathOperation add = (a, b) -> a + b;  // Lambda expression
        System.out.println(add.operation(5, 3));  // Output: 8
    }
}

```
  
* **==Invoke Later:==** used to ensure that GUI updates are executed on the Event Dispatch Thread (Call Stack) in Java Swing. This is used so the frame appears after all the components have loaded.  
  
```
SwingUtilities.invokeLater(() -> {
    // Code to update GUI components
    JFrame frame = new JFrame("Test Frame");
    frame.setVisible(true);
});

```
  
* **==Cast Object to Child: ==**process of converting an object of one class to an object of another class, typically from a parent class to a child class  
  
```
class Animal {}
class Dog extends Animal {}

public class Main {
    public static void main(String[] args) {
        Animal animal = new Dog();
        Dog dog = (Dog) animal;  // Casting parent to child
    }
}

```
  
* **==toString():==** returns a string representation of an object, and if overridden, it can be used to customize how the object’s hash is represented. Hash value is used to identify the object, making it quicker to search for or compare objects.  
  
```
class Person {
    String name;
    Person(String name) { this.name = name; }

    @Override
    public String toString() {
        return "Person{name='" + name + "'}";
    }
}

public class Main {
    public static void main(String[] args) {
        Person p = new Person("Alice");
        System.out.println(p.toString());  // Output: Person{name='Alice'}
    }
}

```
  
* **==Interfaces:==** defines abstract methods that must be implemented by a class, but it cannot be directly instantiated or implemented by itself. A class can only extend one class but can implement multiple interfaces (ActionListener and KeyListener)  
  
```
interface Animal {
    void sound();  // Abstract method
}

class Dog implements Animal {
    @Override
    public void sound() {
        System.out.println("Woof");
    }
}

public class Main {
    public static void main(String[] args) {
        Animal myDog = new Dog();
        myDog.sound();  // Output: Woof
    }
}

```
##   
* **==Java Layouts Manager==**  
  
![Pasted Graphic 2.png](Attachments/Pasted%20Graphic%202.png)  
  
* **==Java String Class==**  
  

| String Method | Description | Example Usage |
| ------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| charAt(int index) | Returns the character at the specified index. | char c = str.charAt(0) |
| substring(int start, int end) | Returns a new substring from start (inclusive) to end (exclusive). | String s = str.substring(1, 4) |
| contains(Sequence s) | Checks if the string contains the specified sequence. | boolean b = str.contains(“abc”) |
| indexOf(String str) | Returns the index of the first occurrence of the specified substring. | int index = str.indexOf(“a”) |
| split(String regex) | Splits the string around matches of the regex. | String[] result = str.split(“,”) |
| equals(Object obj) | Compares this string to the specified object. | boolean b = str.equals(“hello”) |
| replace(String target, String replacement) | Replaces occurrences of target with replacement. | str.replace(“this”, “that”) |
| toCharArray() | Converts the string into a char array. Converting a string to an array-of-characters is useful in some coding interview questions. | char[] arr = str.toCharArray() |
  
  
* **==Java String Builder Class==**  
  

| StringBuilder Method | Description | Example Usage |
| --------------------------------------- | ------------------------------------------------------ | ------------------------------ |
| append(Object obj) | Appends data to the end of StringBuilder. | sb.append(“Hello”); |
| insert(int offset, String str) | Inserts data at a specified position in StringBuilder. | sb.insert(2, “abc”); |
| delete(int start, int end) | Removes a sequence of characters from StringBuilder. | sb.delete(1, 4); |
| replace(int start, int end, String str) | Replaces a sequence of characters with another string. | sb.replace(0, 5, “Hi”); |
| reverse() | Reverses the order of characters in StringBuilder. | sb.reverse(); |
| toString() | Converts StringBuilder to a String. | String result = sb.toString(); |
  
  
  
## **Exception Handling**  
  
* **Exception Handling:** mechanism in Java that allows a program to handle runtime errors, or "exceptions," without crashing. It is done using blocks like try, catch, throw, throws, and finally to catch and manage errors appropriately  
  
```
public class Example {
    public static void main(String[] args) {
        try {
            int result = 10 / 0;  // This will throw an ArithmeticException
        } catch (ArithmeticException e) {
            System.out.println("Error: Division by zero");
        } finally {
            System.out.println("This will always execute");
        }
    }
}

```
  
* **==Try-catch:==** code that might throw an exception is placed inside the try block, and the catch block handles the exception when it occurs  
  
```
public class TryCatchExample {
    public static void main(String[] args) {
        try {
            String s = null;
            System.out.println(s.length());  // Throws a NullPointerException
        } catch (NullPointerException e) {
            System.out.println("Caught exception: " + e.getMessage());
        }
    }
}

```
  
* **==Throws in Header:==** when a method may throw a checked exception, you use the throws keyword in the method signature to declare that it can throw an exception. This lets the caller of the method handle the exception  
  
```
import java.io.*;

public class ThrowsExample {
    public static void main(String[] args) {
        try {
            readFile("nonexistent.txt");
        } catch (IOException e) {
            System.out.println("Caught IOException: " + e.getMessage());
        }
    }

    public static void readFile(String fileName) throws IOException {
        FileReader file = new FileReader(fileName);
        BufferedReader fileInput = new BufferedReader(file);
        fileInput.readLine();
        fileInput.close();
    }
}

```
  
* **Checked Exceptions**: exceptions that the compiler requires to be either caught or declared in the method signature using throws. These are usually exceptions that can be anticipated and recovered from, like IOException, SQLException, etc.  
  
```
public class CheckedExceptionExample {
    public static void main(String[] args) {
        try {
            methodThatThrowsIOException();
        } catch (IOException e) {
            System.out.println("Caught IOException: " + e.getMessage());
        }
    }

    public static void methodThatThrowsIOException() throws IOException {
        throw new IOException("This is a checked exception");
    }
}

```
  
* **Unchecked Exceptions**: exceptions that occur during runtime, and the compiler does not require them to be explicitly handled. These include exceptions like NullPointerException, ArrayIndexOutOfBoundsException, etc  
  
```
public class UncheckedExceptionExample {
    public static void main(String[] args) {
        try {
            methodThatThrowsNullPointerException();
        } catch (NullPointerException e) {
            System.out.println("Caught NullPointerException: " + e.getMessage());
        }
    }

    public static void methodThatThrowsNullPointerException() {
        String s = null;
        s.length();  // Throws NullPointerException (unchecked exception)
    }
}

```
  
  
## **SOLID Design Principles**  
  
* **==S==ingle Responsibility Principle (SRP): **Each class should have only one single responsibility meaning one reason to change (or just a few reasons)  
  
```
class Book {
	String title;
	String author;

	String getTitle() {
		return title;
	}

	void setTitle(String title) {
		this.title = title;
	}

	String getAuthor() {
		return author;
	}

	void setAuthor(String author) {
		this.author = author;
	}
}

class InventoryView {
  Book book;

	InventoryView(Book book) {
		this.book = book;
	}

	void searchBook() {...}
}

```
  
* **==O==pen-Closed Principle (OCP): **Classes should be open for extension but closed for modification  
  
```
public interface BookDiscount {
	String getBookDiscount();
}

class CookbookDiscount implements BookDiscount {
	@Override
	public String getBookDiscount() {
		String discount = "30% between Dec 1 and 24.";
		return discount;
	}
}

class BiographyDiscount implements BookDiscount {
	@Override
	public String getBookDiscount() {
		String discount = "50% on the subject's birthday.";
		return discount;
	}
}

```
  
* **==L==iskov Substitution Principle (LSP): **Objects should be replaceable with their subtypes without altering the correctness of the program  
  
```
class BookDelivery {
	String title;
	int userID;
}

class OfflineDelivery extends BookDelivery {
	void getDeliveryLocations() {...}
}

class OnlineDelivery extends BookDelivery {
	void getSoftwareOptions() {...}
}

```
  
```
class HardcoverDelivery extends OfflineDelivery {
	@Override
	void getDeliveryLocations() {...}
}

class AudiobookDelivery extends OnlineDelivery {
	@Override
	void getSoftwareOptions() {...}
}

```
  
* **==I==nterface Segregation Principle (ISP)**  
* **==D==ependency Inversion Principle (DIP)**  
  
##   
## **UML Diagrams**  
  
* **==UML:==** type of diagram that provide a graphical representation of the classes, interfaces, and objects in an object oriented system  
* **==Dependency==:** when one class needs another to work, but it doesn't own or control it.  
  
```
class Engine {
    void start() {
        System.out.println("Engine starts");
    }
}

class Car {
    Engine engine;

    Car(Engine engine) {
        this.engine = engine;
    }

    void drive() {
        engine.start();
        System.out.println("Car is driving");
    }
}

public class Main {
    public static void main(String[] args) {
        Engine myEngine = new Engine();
        Car myCar = new Car(myEngine);
        myCar.drive();  // Output: Engine starts
                        //          Car is driving
    }
}

```
  
* **Coupling: **degree to which classes are related to each other by dependency  
  
![Image](Attachments/IMG_9685.png)  
  
* **Association**: one can navigate from objects of one class to objects of the other class, usually by following object references (eg: Bank → Customer)  
    * **Composition**: An aggregation relationship where the aggregated objects do not have an existence independent of the containing object (eg: Bank ⤝ Bank Account)   
    * **==Aggregation==**==:== where one object contains another, but they can still exist separately  
  
```
// Example for Aggregation 

import java.util.ArrayList;

class Question {
    private String questionText;
    private String answer;

    public Question(String questionText, String answer) {
        this.questionText = questionText;
        this.answer = answer;
    }

    public String getQuestionText() {
        return questionText;
    }

    public String getAnswer() {
        return answer;
    }
}

public class Quiz {
    private ArrayList<Question> questions;  // Quiz contains multiple questions

    public Quiz() {
        questions = new ArrayList<>();
    }

    public void addQuestion(Question question) {
        questions.add(question);  // Add a question to the quiz
    }

    public void printQuiz() {
        for (Question question : questions) {
            System.out.println(question.getQuestionText());
        }
    }

    public static void main(String[] args) {
        // Create individual Question objects
        Question q1 = new Question("What is the capital of France?", "Paris");
        Question q2 = new Question("What is 2 + 2?", "4");

        // Create a Quiz and add questions to it
        Quiz quiz = new Quiz();
        quiz.addQuestion(q1);
        quiz.addQuestion(q2);

        // Print quiz questions
        quiz.printQuiz();
    }
}

```
  
* **==Inheritance:==** way for one class to get features or abilities from another class  
  
```
class Animal {
    void sound() {
        System.out.println("Animal makes a sound");
    }
}

class Dog extends Animal {
    void sound() {
        System.out.println("Dog barks");
    }
}

public class Main {
    public static void main(String[] args) {
        Dog dog = new Dog();
        dog.sound();  // Output: Dog barks
    }
}

```
  
* **==Implementation==**==:== when a class agrees to follow certain rules or methods outlined in an interface  
  
```
interface Vehicle {
    void move();
}

class Car implements Vehicle {
    public void move() {
        System.out.println("Car moves");
    }
}

public class Main {
    public static void main(String[] args) {
        Vehicle myCar = new Car();
        myCar.move();  // Output: Car moves
    }
}

```
  
![Relationship](Attachments/Image.heic)  
  
  
## **Design Patterns**  
  
* **==Observer Pattern:==** multiple objects (observers) react to changes in a subject  
  
```
import java.util.ArrayList;
import java.util.List;

// Subject (Observable)
class Subject {
    private List<Observer> observers = new ArrayList<>();
    private String state;

    public void setState(String state) {
        this.state = state;
        notifyObservers();
    }

    public void addObserver(Observer observer) {
        observers.add(observer);
    }

    private void notifyObservers() {
        for (Observer observer : observers) {
            observer.update(state);
        }
    }
}

// Observer Interface
interface Observer {
    void update(String state);
}

// Concrete Observer
class ConcreteObserver implements Observer {
    private String name;

    public ConcreteObserver(String name) {
        this.name = name;
    }

    public void update(String state) {
        System.out.println(name + " received update: " + state);
    }
}

// Usage
public class ObserverPatternDemo {
    public static void main(String[] args) {
        Subject subject = new Subject();
        Observer obs1 = new ConcreteObserver("Observer 1");
        Observer obs2 = new ConcreteObserver("Observer 2");

        subject.addObserver(obs1);
        subject.addObserver(obs2);

        subject.setState("New State!");  // Both observers receive an update
    }
}

```
  
* **==State Pattern:==** the object’s behavior changes dynamically based on its internal state  
  
```
// State Interface
interface State {
    void handle();
}

// Concrete States
class StartState implements State {
    public void handle() {
        System.out.println("Game is in Start State");
    }
}

class StopState implements State {
    public void handle() {
        System.out.println("Game is in Stop State");
    }
}

// Context
class Context {
    private State state;

    public void setState(State state) {
        this.state = state;
    }

    public void applyState() {
        state.handle();
    }
}

// Usage
public class StatePatternDemo {
    public static void main(String[] args) {
        Context context = new Context();

        context.setState(new StartState());
        context.applyState();

        context.setState(new StopState());
        context.applyState();
    }
}

```
  
* **==Object Pool:==** reuses limited objects instead of creating/destroying them frequently  
  
```
import java.util.ArrayList;
import java.util.List;

// Object Pool
class ObjectPool {
    private List<Resource> available = new ArrayList<>();
    private List<Resource> inUse = new ArrayList<>();

    public Resource acquire() {
        if (available.isEmpty()) {
            available.add(new Resource());
        }
        Resource instance = available.remove(0);
        inUse.add(instance);
        return instance;
    }

    public void release(Resource instance) {
        inUse.remove(instance);
        available.add(instance);
    }
}

// Resource (Reusable Object)
class Resource {
    public void use() {
        System.out.println("Using resource...");
    }
}

// Usage
public class ObjectPoolDemo {
    public static void main(String[] args) {
        ObjectPool pool = new ObjectPool();

        Resource res1 = pool.acquire();
        res1.use();

        pool.release(res1);  // Releasing back to the pool

        Resource res2 = pool.acquire(); // Reusing the same resource
        res2.use();
    }
}

```
  
Design Patterns followed by Google: [Design Patterns](https://sourcemaking.com/design_patterns)  
  
  
## Observer Pattern Example:  
  
![Subject](Attachments/SCR-20250304-sluf.png)  
  
```
import java.util.*;

class Subject {
    private List<Observer> observers = new ArrayList<>();

    public void addPropertyChangeListener(Observer observer) {
        observers.add(observer);
    }

    public void firePropertyChange() {
        for (Observer observer : observers) {
            observer.update();
        }
    }
}

```
  
```
interface Observer {
    void update();
}

```
  
```
class ConcreteObserver1 implements Observer {
    @Override
    public void update() {
        System.out.println("ConcreteObserver1 notified of change.");
    }
}

class ConcreteObserver2 implements Observer {
    @Override
    public void update() {
        System.out.println("ConcreteObserver2 notified of change.");
    }
}

```
  
```
public class ObserverPatternDemo {
    public static void main(String[] args) {
        Subject subject = new Subject();
        
        Observer observer1 = new ConcreteObserver1();
        Observer observer2 = new ConcreteObserver2();
        
        subject.addPropertyChangeListener(observer1);
        subject.addPropertyChangeListener(observer2);
        
        System.out.println("Changing state in Subject...");
        subject.firePropertyChange();  // Notifies all observers
    }
}

```
  
> ***Note: ****The PropertyChangeSupport.fire() method is provided by the Java Runtime.*  
