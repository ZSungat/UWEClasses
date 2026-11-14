public class ClassExercise {
    public static void main(String[] args) {
        Student std  = new Student();
        std.name = "Sungat";
        std.test1 = 23;
        std.test2 = 96;
        std.test3 = 42;
        System.out.println(std.name + " : " + std.AverageTestScore());
    }
}
class Student {
    public String name;
    public double test1, test2, test3;

    public double AverageTestScore() {
        return (test1 + test2 + test3) / 3;
    }
}
