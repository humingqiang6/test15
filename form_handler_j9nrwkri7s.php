<?php
/**
 * Form Processing Script
 * Handles form submission with validation and sanitization
 */

// Function to sanitize input data
function sanitizeInput($data) {
    $data = trim($data);
    $data = stripslashes($data);
    $data = htmlspecialchars($data);
    return $data;
}

// Check if form is submitted
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    
    // Define variables and initialize with empty values
    $name = $email = $message = "";
    $nameErr = $emailErr = $messageErr = "";
    $hasError = false;
    
    // Process name field
    if (empty($_POST["name"])) {
        $nameErr = "Name is required";
        $hasError = true;
    } else {
        $name = sanitizeInput($_POST["name"]);
        // Check if name only contains letters and whitespace
        if (!preg_match("/^[a-zA-Z-' ]*$/", $name)) {
            $nameErr = "Only letters and white space allowed";
            $hasError = true;
        }
    }
    
    // Process email field
    if (empty($_POST["email"])) {
        $emailErr = "Email is required";
        $hasError = true;
    } else {
        $email = sanitizeInput($_POST["email"]);
        // Check if email is well-formed
        if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
            $emailErr = "Invalid email format";
            $hasError = true;
        }
    }
    
    // Process message field
    if (empty($_POST["message"])) {
        $messageErr = "Message is required";
        $hasError = true;
    } else {
        $message = sanitizeInput($_POST["message"]);
    }
    
    // If no errors, process the form
    if (!$hasError) {
        // In a real application, you would save to database or send email here
        echo "<h2>Form Submitted Successfully!</h2>";
        echo "<p><strong>Name:</strong> " . $name . "</p>";
        echo "<p><strong>Email:</strong> " . $email . "</p>";
        echo "<p><strong>Message:</strong> " . $message . "</p>";
        
        // Example: Save to a log file (optional)
        $logData = date('Y-m-d H:i:s') . " - Name: " . $name . ", Email: " . $email . ", Message: " . $message . "\n";
        file_put_contents("form_submissions.log", $logData, FILE_APPEND | LOCK_EX);
        
        exit(); // Stop further execution
    }
}

// If script is accessed directly without POST, show the form
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Form Processing Example</title>
    <style>
        .error {color: #FF0000;}
        .form-container {max-width: 500px; margin: 20px auto; padding: 20px; border: 1px solid #ccc; border-radius: 5px;}
        .form-group {margin-bottom: 15px;}
        label {display: block; margin-bottom: 5px; font-weight: bold;}
        input[type="text"], input[type="email"], textarea {width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box;}
        textarea {height: 100px; resize: vertical;}
        input[type="submit"] {background-color: #4CAF50; color: white; padding: 10px 15px; border: none; border-radius: 4px; cursor: pointer; width: 100%;}
        input[type="submit"]:hover {background-color: #45a049;}
    </style>
</head>
<body>
    <div class="form-container">
        <h2>Contact Form</h2>
        <p><span class="error">* required field</span></p>
        <form method="post" action="<?php echo htmlspecialchars($_SERVER["PHP_SELF"]);?>">
            <div class="form-group">
                <label for="name">Name <span class="error">* <?php echo $nameErr;?></span></label>
                <input type="text" id="name" name="name" value="<?php echo isset($_POST['name']) ? $name : ''; ?>">
            </div>
            
            <div class="form-group">
                <label for="email">Email <span class="error">* <?php echo $emailErr;?></span></label>
                <input type="email" id="email" name="email" value="<?php echo isset($_POST['email']) ? $email : ''; ?>">
            </div>
            
            <div class="form-group">
                <label for="message">Message <span class="error">* <?php echo $messageErr;?></span></label>
                <textarea id="message" name="message"><?php echo isset($_POST['message']) ? $message : ''; ?></textarea>
            </div>
            
            <div class="form-group">
                <input type="submit" value="Submit">
            </div>
        </form>
    </div>
</body>
</html>