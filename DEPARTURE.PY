<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title> DEPARTURE — Airline Reservation System</title>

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
    const fields = ["name", "flight", "departure", "seat", "date"];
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

<header>'DEPARTURE'</header>

<div class="container">
    <form method="POST" onsubmit="return validateReservation()">
        
    <label>Departure Date/Time</label>
        <input type="date" id="date" name="date" value="{{ form_values.date }}" >
         <input type="time" id="time" name="time" value="{{ form_values.time }}">
    <label>Arrival  Date/Time</label>
        <input type="date" id="date" name="date" value="{{ form_values.date }}" >
         <input type="time" id="time" name="time" value="{{ form_values.time }}">
    
    <label>Type of Flight</label>
        <input type="text" id="flight" name="flight" placeholder="e.g., AA204" value="{{ Round Trip 300s, one way 200, connecting flight 100.flight }}">
        
    <label> Flight SEAT</label>
        <input type="text" id="flight" name="SEAT" placeholder="e.g., AA204" value="{{ A10,B15,C7,F10 }}">
        

        <label>Base Ticket Price ($)</label>
        <input type="text" id="base" name="base" placeholder="e.g., $375">

        
        <button type="submit"> <a href="PRICE.php"> <b>BOOK TICKET </b> </a></button> 
    </form>

</div>

</body>
</html>
