<script>
    let buffer = $state('');
    let destination = $state('');
    function submitSearch(){
        destination = buffer;
    }
</script>
<main>
    <h1>BU Bus System</h1>
    <p>Find the best way to get around Binghamton University!</p>
    <input type="text" bind:value={buffer} placeholder="Where do you want to go?" />

    <button onclick={submitSearch}>Find Route</button>
    
    <p>Destination: {destination}</p>
    
</main>

<style>
    main {
        max-width: 500px;
        margin: 100px auto;
        text-align: center;
        font-family: Arial, sans-serif;
    }

    h1 {
        color: #006b54;
    }

    input {
        padding: 12px;
        width: 70%;
        margin-bottom: 15px;
    }

    button {
        padding: 12px 20px;
        background-color: #006b54;
        color: white;
        border: none;
        border-radius: 5px;
        cursor: pointer;
    }
</style>