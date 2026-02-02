<?php
// booked.php — backend logic for processing destination info

$bookedMessage = "";

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $city = $_POST["city"] ?? "";
    $country = $_POST["country"] ?? "";
    $airport = $_POST["airport"] ?? "";

    if ($city && $country && $airport) {
        $destinationMessage = "Destination set: $city, $country — Airport Code: $airport.";
    } else {
        $destinationMessage = "All fields must be completed before submitting.";
    }
}
?>
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title> BOOKED — Airline Reservation System</title>

<style>
    body {
        margin: 0;
        padding: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(135deg, #004e92, #000428);
        color: #fff;
        text-transform: uppercase;
    }

    header {
        background: rgba(0,0,0,0.5);
        padding: 20px;
        text-align: center;
        font-size: 2rem;
        letter-spacing: 3px;
    }

    .container {
        width: 90%;
        max-width: 600px;
        margin: 40px auto;
        background: rgba(255,255,255,0.1);
        padding: 25px;
        border-radius: 10px;
        backdrop-filter: blur(6px);
    }

    label {
        display: block;
        margin-top: 15px;
        font-size: 1rem;
    }

    input {
        width: 100%;
        padding: 10px;
        margin-top: 5px;
        border-radius: 5px;
        border: none;
        font-size: 1rem;
    }

    button {
        margin-top: 20px;
        width: 100%;
        padding: 12px;
        background: #ff9800;
        border: none;
        border-radius: 5px;
        font-size: 1.1rem;
        cursor: pointer;
    }

    button:hover {
        background: #ffb74d;
    }

    .result {
        margin-top: 25px;
        padding: 15px;
        background: rgba(0,0,0,0.3);
        border-radius: 5px;
        font-size: 1.1rem;
        text-align: center;
    }
</style>

<script>
// JavaScript validation
function validateDestination() {
    const city = document.getElementById("city").value.trim();
    const country = document.getElementById("country").value.trim();
    const airport = document.getElementById("airport").value.trim();

    if (!city || !country || !airport) {
        alert("All fields are required.");
        return false;
    }
    return true;
}
</script>

</head>
<body>

<header> "YOUR FLIGHT IS <B> BOOKED"!</B> 
        </header>

<div class="container">
    <form method="POST" onsubmit="return validateDestination()">

        <button type="submit">See Your Destination</button>
        
    </form>

    <?php if ($destinationMessage): ?>
        <div class="result">
            <?php echo $destinationMessage; ?>
        </div>
    <?php endif; ?>
</div>

</body>

</html>
