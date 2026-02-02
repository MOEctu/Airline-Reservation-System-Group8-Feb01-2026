<?php
// flight search.Py — backend logic for creating a reservation

$reservationMessage = "";

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $name = trim($_POST["name"] ?? "");
    $flight = trim($_POST["flight"] ?? "");
    $destination = trim($_POST["destination"] ?? "");
    $seat = trim($_POST["seat"] ?? "");
    $date = trim($_POST["date"] ?? "");

    if ($name && $flight && $destination && $seat && $date) {
        $reservationMessage = 
            "Reservation Confirmed for $name — Flight $flight to $destination on $date (Seat $seat).";
    } else {
        $reservationMessage = "All fields must be completed before submitting.";
    }
}
?>
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title> Flight Search — Airline Reservation System</title>

<style>
    body {
        margin: 0;
        padding: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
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
        max-width: 650px;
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

    input, select {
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
function validateReservation() {
    const fields = ["name", "flight", "destination", "seat", "date"];
    for (let f of fields) {
        if (!document.getElementById(f).value.trim()) {
            alert("All fields are required.");
            return false;
        }
    }
    return true;
}
</script>

</head>
<body>

<header>'Flight Search'</header>

<div class="container">
    <form method="POST" onsubmit="return validateReservation()">

        <label>Passenger Name: </label>
        <input type="text" id="name" name="name" placeholder="e.g.,    Juvie,  Sharon,  Mauricio,  Shafqat Shad">

        <label>DEPARTURE LOCATION: </label>
        <input type="text" id="DEPARTURE" name="DEPARTURE" placeholder="e.g., Colorado Technical University, Spring">
        
        <label>Travel Date</label>
        <input type="date" id="date" name="date">
        
        <label>Destination</label>
        <input type="text" id="destination" name="destination" placeholder="e.g., Colorado Technical University, Spring">

    <label>Arrival  Date/Time</label>
        <input type="date" id="date" name="date" value="{{ form_values.date }}" >
        
        <button type="submit"> <a href="SEARCH FLIGHT.php">SEARCH FLIGHT 
        </a></button> 
        
        
    </form>

    <?php if ($reservationMessage): ?>
        <div class="result">
            <?php echo $reservationMessage; ?>
        </div>
    <?php endif; ?>
</div>

</body>
</html>
