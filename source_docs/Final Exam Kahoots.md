# Final Exam Kahoots  
  
  
## Git and GitKraken  
  
**What definition best describes a commit ? ==Records the state of your working directory into a git repo==**  
  
**Which command brings remote changes into your working directory? ==git pull==**  
  
**True or false: Merging creates a new commit. ==True==**  
  
**True or false: Merging creates a new commit on the source branch. ==False==**  
  
**What statement best describes what a branch is in Git? ==An independent 'line' of coding that is often used to create new features.==**  
  
**True or false: Local repositories are typically stored in the cloud. ==False==**  
  
![Added brackets for meals while loog](Attachments/Image.heic)  
  
**True or false: The Deleted-somefile.txt branch in the image above is present only on the local repository. ==False==**  
  
![foced package error.](Attachments/Image.heic)  
  
**True or false: The graph above shows only one merge commit. ==True==**  
  
![Added None option to Music menu](Attachments/Image.heic)  
  
**True or false: The AddCustomMusicFeature branch has been merged into main. ==False==**  
  
**Which action does 'git push' perform? ==Upload local changes to remote repository==**  
  
**What does the term 'merge conflict' mean? ==Code changes overlap from two commits or merges==**  
  
**Which GitKraken feature aids in visualizing branches? ==Commit graph==**  
  
**Which command-line git command creates a new branch? ==git branch==**  
  
**What is a main advantage of using branches? ==isolate features==**  
  
**What does 'git clone' do? ==Sets the origin to a remote repo and makes a local copy of it==**  
  
  
## Encapsulation Polymorphism Listeners  
  
**True or false: Static methods can be overridden. ==False==**  
  
**What is polymorphism in Java? ==Object behaving differently==**  
  
**Which keyword is used for inheritance? ==extends==**  
  
**True or false: Listeners are used for events. ==True==**  
  
**How do you declare a static method? ==static void method()==**  
  
**Which class is the superclass of all classes? ==Object==**  
  
**Which listener is used for button clicks? ==ActionListener==**  
  
**What does 'super' keyword do? ==Access superclass methods==**  
  
**Which method is called at object creation? ==Constructor==**  
  
**What is the use of 'this' keyword? ==Refer current object==**  
  
**What is the default value of a boolean? ==false==**  
  
**Which access modifier is most restrictive? ==private==**  
  
**What is encapsulation? ==Hiding data==**  
  
  
## Debugging  
  
**True or false: Breakpoints pause code execution. ==True==**  
  
**What does the call stack show? ==Function execution order==**  
  
**Which control resumes code execution? ==Continue==**  
  
**True or false: You can have multiple breakpoints. ==True==**  
  
**What happens when you hit a breakpoint? ==Code stops running==**  
  
**What does 'Step Into' do? ==Enter function calls==**  
  
**True or false: The call stack can be empty. ==False==**  
  
**What does 'Step Out' do? ==Finish current function==**  
  
**True or false: Breakpoints can be conditional. ==True==**  
  
**What does 'Continue' do? ==Resume until next breakpoint==**  
  
  
## Exception Handling  
  
**True or false: try-catch is for error handling. ==True==**  
  
**True or false: 'throws' declares exceptions. ==True==**  
  
**True or false: 'throw' creates exceptions. ==True==**  
  
**What does 'try' block do? ==Executes code==**  
  
**Which keyword is used to handle exceptions? ==catch==**  
  
**Which exception is for invalid numbers? ==NumberFormatException==**  
  
**Which block is optional in try-catch? ==finally==**  
  
**What follows 'try' in try-catch? ==catch==**  
  
  
## Observer Pattern  
  
**What does the Observer pattern do? ==Updates objects automatically==**  
  
**True or false: Observer uses inheritance. ==False==**  
  
**How does Observer pattern communicate? ==Callback methods==**  
  
**Complete: Observer pattern is for... ==Event handling==**  
  
**Which is a benefit of Observer? ==Loose coupling==**  
  
**What triggers Observer updates? ==Subject state change==**  
  
**What is a ConcreteObserver? ==Specific observer implementation==**  
  
**What is a Subject in Observer?== Event source==**  
  
**Why use Observer pattern? ==To handle events==**  
  
  
## State Pattern  
  
**Which pattern allows object state change? ==State==**  
  
**State pattern uses polymorphism. ==True==**  
  
**State pattern increases code complexity. ==False==**  
  
**What is a key benefit of State pattern? ==Simplifies code==**  
  
**State pattern uses interfaces or abstract classes. ==True==**  
  
**State pattern helps manage what? ==Object states==**  
  
**Complete the sentence: State pattern is ideal for... ==Complex state logic==**  
  
  
## Object Pooling  
  
**What is the main purpose of Object Pool? ==Manage memory efficiently==**  
  
**Which scenario benefits from Object Pool? ==High object creation frequency==**  
  
**True or false: Object Pool can reduce garbage collection. ==True==**  
  
**How does Object Pool improve performance? ==By reusing objects==**  
  
**Which of these is a drawback of Object Pool? ==Increased complexity==**  
  
**True or false: Object Pool is suitable for all applications. ==False==**  
  
**What type of objects are typically pooled? ==Expensive to create==**  
  
**True or false: Object Pool can lead to resource leaks. ==True==**  
  
  
## Comparisons in Java  
  
**For a class to have a natural ordering it must implement which of the following interfaces? ==The Comparable interface==**  
  
**For a class A to permit itself to be sorted in custom ways, there must be classes that implement which interface. ==Comparator==**  
  
**The Comparator interface is used create comparators that implement custom orderings other than natural. ==True==**  
  
**What kind of comparisons are performed by a class that implements the Comparator interface. ==Any two objects==**  
  
**Which of the following methods is provided but not implemented by Comparator? ==compare()==**  
  
**What is the return type of compare()? ==int==**  
  
**What is a lambda expression in Comparator? ==A shorthand for Comparator==**  
  
**Which statement sorts the Person array, p, in ascending order by name. Assume C = Comparator. ==Arrays.sort(p, C.comparing(Person::getName)==**  
  
**Code that uses the Comparator.comparing() method can pass in a method from the class whose instances are being sorted. ==True==**  
  
**Which statement sorts the Person array, p, in ascending order by age using a lambda function . Assume C = Comparator. ==Arrays.sort(p, C.comparingInt(Person::getAge));== and ==Arrays.sort(p, C.comparingInt(p -> p.getAge));==**  
  
**A class can define its own natural sorting order by implementing the compareTo() method of the Comparable interface. ==True==**  
  
**A class that implements the compareTo() method of the Comparable interface defines the class's natural ordering. ==True ==**  
  
  
## Java Multithreading   
  
**What does Runnable interface do? ==Defines a task that can be run by a Thread==**  
  
**Which method can be called from any context and pauses a thread. ==sleep()==**  
  
**What is the purpose of notify()? ==Wakes up a single thread that is paused because it is waiting on an object.==**  
  
**Which keyword is used for synchronization? ==synchronized==**  
  
**True or false: Threads can run in parallel. ==True==**  
  
**What does the wait() method do? ==Releases a lock on an object and pauses until it is notified it can resume.==**  
  
**Which is a benefit of using threads? ==Improves performance==**  
  
**Which method is used to start a thread? ==start()==**  
  
**What does the join() method do? ==A parent thread uses join() to wait for a child thread to terminate.==**  
  
**If a class implement the Runnable inteface, which of the following methods must it implement? ==run()==**  
  
**True or false: Threads can run simultaneously. ==True==**  
  
**What does "synchronized" do to (non-static) code. ==Marks code that can be executed by only one Thread per "object" instance.==**  
  
  
## Maps, Sets and Complexity  
  
**True or false: TreeMap has O(1) access time complexity. ==False==**  
  
**Which Set maintains insertion order? ==LinkedHashSet==**  
  
**What is the average time Big O for HashSet insert/contains/delete operations? ==O(1)==**  
  
**How does LinkedHashSet store elements? ==In insertion order==**  
  
**What is the worst-case time complexity for HashMap access? ==O(n)==**  
  
**Why is the worst-case time complexity for HashMap access O(n)? ==Because the keys may collide in the same hash bucket==**  
  
**What is the average memory complexity for HashMap access? ==O(1)==**  
  
**Why is the average memory complexity for HashMap access O(1)? ==A typical HashMap won't have collisions so each insert has similar time== and ==Because each HashMap insert is usually independent of others==**  
  
**What is the average time complexity for TreeSet insert/delete/contain operations? ==O(log n)==**  
  
**Why is the average time complexity for TreeSet insert/delete/contain operations O(log n)? ==Because TreeSet data is stored in a balanced tree with height log n==**  
  
**How does memory complexity scale for a TreeMap? ==O(n)==**  
  
**How does HashSet handle element ordering? ==No ordering is guaranteed==**  
  
**What is the typical Big O for direct sorting of a HashSet. ==A HashSet is not directly sortable.==**  
  
  
## CS3354 Concepts Quiz  
  
**What is the purpose of encapsulation? ==Hiding implementation details==**  
  
**Which tools are used for version control? ==Git and GitKraken==**  
  
**True or false: Inheritance allows code reuse. ==True==**  
  
**What does polymorphism allow in OOP?  ==Method overriding and method overloading==**  
  
**Which data structure has no guaranteed order? ==HashSet==**  
  
**What is the role of the staging area in Git? ==Prepare code for commit==**  
  
**Which principle states classes should be open for extension? ==Open/Closed Principle==**  
  
**What does a HashMap not guarantee? ==Order of elements==**  
  
**True or false: A class can inherit from multiple classes. ==False==**  
  
**What is the main purpose of a try-catch block? ==To handle exceptions==**  
  
**Which collection does not allow duplicate values? ==Set==**  
  
**What does the Observer Pattern do? ==Notifies an observer when a subject changes state==**  
  
**What are key features of a TreeSet? ==No duplicates, Natural ordering==**  
  
**True or false: A class can be abstract and instantiated. ==False==**  
  
**What is the main benefit of using interfaces? ==Multiple implementations of behaviors and methods==**  
  
**What is the purpose of the finally block after a try-catch? ==Always executes after the try or the catch==**  
  
**What is the main use of GitKraken? ==Version and change control==**  
