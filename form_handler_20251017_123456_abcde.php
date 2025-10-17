<?php
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Обработка данных формы
    $name = htmlspecialchars($_POST['name'] ?? '');
    $email = htmlspecialchars($_POST['email'] ?? '');
    
    // Пример вывода данных
    echo "<h2>Полученные данные:</h2>";
    echo "<p><strong>Имя:</strong> {$name}</p>";
    echo "<p><strong>Email:</strong> {$email}</p>";
    
    // Здесь можно добавить логику сохранения в файл или базу данных
} else {
    // Показать форму, если данные не отправлены
    ?>
    <form method="post">
        <label for="name">Имя:</label>
        <input type="text" id="name" name="name" required><br><br>
        
        <label for="email">Email:</label>
        <input type="email" id="email" name="email" required><br><br>
        
        <button type="submit">Отправить</button>
    </form>
    <?php
}
?>