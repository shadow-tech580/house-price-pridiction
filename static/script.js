function increment(id, max) {
    const el = document.getElementById(id);
    if (parseInt(el.value) < max) el.value = parseInt(el.value) + 1;
}

function decrement(id) {
    const el = document.getElementById(id);
    if (parseInt(el.value) > 1) el.value = parseInt(el.value) - 1;
}

async function predict() {
    const location = document.getElementById('location').value;
    const sqft     = document.getElementById('sqft').value;
    const bhk      = document.getElementById('bhk').value;
    const bath     = document.getElementById('bath').value;

    const btn = document.querySelector('.predict-btn');
    btn.innerHTML = '<span class="btn-icon">⏳</span> Predicting...';
    btn.disabled = true;

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ location, sqft, bhk, bath })
        });

        const data = await response.json();
        const price = data.price;
        const pricePerSqft = data.price_per_sqft;

        // Badge
        let badge = '';
        if (price < 50) {
            badge = '<span style="background:rgba(72,199,142,0.2);color:#48c78e;">Budget Friendly</span>';
        } else if (price < 150) {
            badge = '<span style="background:rgba(255,183,77,0.2);color:#ffb74d;">Mid Range</span>';
        } else {
            badge = '<span style="background:rgba(255,100,100,0.2);color:#ff6464;">Premium</span>';
        }

        // Update UI
        document.getElementById('resultPrice').innerHTML = `₹ ${price.toFixed(2)} <span style="font-size:1.5rem;font-weight:400">Lakhs</span>`;
        document.getElementById('resultSqft').innerHTML  = `₹ ${pricePerSqft.toLocaleString()} per sqft`;
        document.getElementById('resultBadge').innerHTML = badge;
        document.getElementById('detailLocation').innerHTML = `📍 ${location}`;
        document.getElementById('detailSize').innerHTML     = `📐 ${sqft} sqft`;
        document.getElementById('detailBhk').innerHTML      = `🛏 ${bhk} BHK`;
        document.getElementById('detailBath').innerHTML     = `🚿 ${bath} Bathrooms`;

        // Show result
        const card = document.getElementById('resultCard');
        card.style.display = 'block';
        card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

    } catch (err) {
        alert('Prediction failed. Make sure Flask server is running.');
    }

    btn.innerHTML = '<span class="btn-icon">✦</span> Predict Price';
    btn.disabled = false;
}