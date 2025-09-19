# Comparison  
  
## Comparable  
  
### Students.sort(null)  
  
```
import java.util.ArrayList;
import java.util.List;

public class StudentSortingExample {

    static class Student implements Comparable<Student> {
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
        public String toString() {
            return name + " (GPA: " + gpa + ")";
        }

        // Natural ordering: sort by name (alphabetically)
        @Override
        public int compareTo(Student other) {
            // This will use the natural ordering of Strings
            return this.name.compareTo(other.name);
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Alice", 3.9));
        students.add(new Student("Sarahana", 3.5));
        students.add(new Student("Mireya", 4.0));

        // Sort the students using the natural ordering specified above
        students.sort(null);

        System.out.println("Students sorted by natural order (by name):");
        for (Student student : students) {
            System.out.println(student);
        }
    }
}

```
  
### Collections.sort(null)  
  
```
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class StudentSortingExample {

    static class Student implements Comparable<Student> {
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
        public String toString() {
            return name + " (GPA: " + gpa + ")";
        }

        // Natural ordering: sort by name (alphabetically)
        @Override
        public int compareTo(Student other) {
            // This will use the natural ordering of Strings
            return this.name.compareTo(other.name);
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Alice", 3.9));
        students.add(new Student("Sarahana", 3.5));
        students.add(new Student("Mireya", 4.0));

        // Use the static sort method from Collections to invoke the natural
        // ordering sort implemented in the Student class
        Collections.sort(students);

        System.out.println("Students sorted by natural order (by name) using Collections sort:");
        for (Student student : students) {
            System.out.println(student);
        }
    }
}

```
  
### Array instead of ArrayList  
  
```
import java.util.Arrays;

public class StudentSortingExample {

    static class Student implements Comparable<Student> {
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
        public String toString() {
            return name + " (GPA: " + gpa + ")";
        }

        // Natural ordering: sort by name (alphabetically)
        @Override
        public int compareTo(Student other) {
            // This will use the natural ordering of Strings
            return this.name.compareTo(other.name);
        }
    }

    public static void main(String[] args) {
        Student[] students = new Student[3];
        students[0] = new Student("Alice", 3.9);
        students[1] = new Student("Sarahana", 3.5);
        students[2] = new Student("Mireya", 4.0);

        Arrays.sort(students);

        System.out.println("Students sorted by natural order (using Arrays):");
        for (Student student : students) {
            System.out.println(student);
        }
    }
}

```
  
### Change GPA sort to descending  
  
```
import java.util.Arrays;

public class StudentSortingExample {

    static class Student implements Comparable<Student> {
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
        public String toString() {
            return name + " (GPA: " + gpa + ")";
        }

        // Natural ordering: sort by GPA (increasingly)
        @Override
        public int compareTo(Student other) {
            // This will use the natural ordering of doubles
            return Double.compare(this.gpa, other.gpa);
        }
    }

    public static void main(String[] args) {
        Student[] students = new Student[3];
        students[0] = new Student("Alice", 3.9);
        students[1] = new Student("Sarahana", 3.5);
        students[2] = new Student("Mireya", 4.0);

        Arrays.sort(students).reversed;

        System.out.println("Students sorted by natural order (using Arrays):");
        for (Student student : students) {
            System.out.println(student);
        }
    }
}

```
  
## Comparator  
  
### Use comparator for comparing  
  
```
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class StudentSortingExample {

    static class Student implements Comparable<Student> {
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
        public String toString() {
            return name + " (GPA: " + gpa + ")";
        }

        // Natural ordering: sort by name (alphabetically)
        @Override
        public int compareTo(Student other) {
            // This will use the natural ordering of Strings
            return this.name.compareTo(other.name);
        }
    }

    // Custom comparator for sorting students by GPA in ascending order.
    static class StudentGpaComparatorAscending implements Comparator<Student> {
        @Override
        public int compare(Student s1, Student s2) {
            // For ascending order, compare s1 to s2.
            return Double.compare(s1.getGpa(), s2.getGpa());
        }
    }

    // Custom comparator for sorting students by GPA in descending order.
    static class StudentGpaComparatorDescending implements Comparator<Student> {
        @Override
        public int compare(Student s1, Student s2) {
            // For descending order, compare s2 to s1.
            return Double.compare(s2.getGpa(), s1.getGpa());
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Alice", 3.9));
        students.add(new Student("Sarahana", 3.8));
        students.add(new Student("Mireya", 4.0));

        // Sort the students using the natural ordering specified above
        students.sort(null);

        System.out.println("\nStudents sorted by natural order (by name):");
        for (Student student : students) {
            System.out.println(student);
        }

        // Sorting the list using the comparing() method to use a method in the Student
        // class to do the sorting in ascending order
        students.sort(Comparator.comparing(Student::getGpa));
        System.out.println("\nStudents sorted by GPA (ascending):");
        for (Student student : students) {
            System.out.println(student);
        }

        // Sorting the list using the comparing() method to use a method in the Student
        // class to do the sorting and reverse the order from above.
        students.sort(Comparator.comparing(Student::getGpa).reversed());
        System.out.println("\nStudents sorted by GPA (Descending):");
        for (Student student : students) {
            System.out.println(student);
        }
    }
}

```
  
### Custom GPA sort ascending   
  
```
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class StudentSortingExample {

    static class Student implements Comparable<Student> {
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
        public String toString() {
            return name + " (GPA: " + gpa + ")";
        }

        // Natural ordering: sort by name (alphabetically)
        @Override
        public int compareTo(Student other) {
            // This will use the natural ordering of Strings
            return this.name.compareTo(other.name);
        }
    }

    // Custom comparator for sorting students by GPA in ascending order.
    static class StudentGpaComparatorAscending implements Comparator<Student> {
        @Override
        public int compare(Student s1, Student s2) {
            // For descending order, compare s2 to s1.
            return Double.compare(s1.getGpa(), s2.getGpa());
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Alice", 3.9));
        students.add(new Student("Sarahana", 3.8));
        students.add(new Student("Mireya", 4.0));

        // Sort the students using the natural ordering specified above
        students.sort(null);

        System.out.println("Students sorted by natural order (by name):");
        for (Student student : students) {
            System.out.println(student);
        }

        // Sorting the list using the custom GPA comparator (ascending order).
        students.sort(new StudentGpaComparatorAscending());
        System.out.println("\nStudents sorted by GPA (ascending):");
        for (Student student : students) {
            System.out.println(student);
        }
    }
}

```
