public class StudentInfo_8372 {
    // 学生姓名
    private String name;
    // 学生年龄
    private int age;
    // 学生ID
    private String studentId;

    // 构造函数
    public StudentInfo_8372(String name, int age, String studentId) {
        this.name = name;
        this.age = age;
        this.studentId = studentId;
    }

    // 获取学生姓名
    public String getName() {
        return name;
    }

    // 设置学生姓名
    public void setName(String name) {
        this.name = name;
    }

    // 获取学生年龄
    public int getAge() {
        return age;
    }

    // 设置学生年龄
    public void setAge(int age) {
        if (age > 0) {
            this.age = age;
        }
    }

    // 获取学生ID
    public String getStudentId() {
        return studentId;
    }

    // 设置学生ID
    public void setStudentId(String studentId) {
        this.studentId = studentId;
    }

    // 显示学生信息
    public void displayInfo() {
        System.out.println("学生信息:");
        System.out.println("  姓名: " + this.name);
        System.out.println("  年龄: " + this.age);
        System.out.println("  ID: " + this.studentId);
    }

    // 主方法，用于测试
    public static void main(String[] args) {
        StudentInfo_8372 student1 = new StudentInfo_8372("张三", 20, "S001");
        student1.displayInfo();

        student1.setAge(21);
        System.out.println("\n修改年龄后:");
        student1.displayInfo();
    }
}