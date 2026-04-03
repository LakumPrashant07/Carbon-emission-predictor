var map = L.map('map').setView([20, 0], 2);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

let geojsonLayer;
let barChart;
let lineChart;

// Color function
function getColor(value) {
    if (!value || value <= 0) return '#fbfbfa';

    return value > 10000 ? '#380211' :
           value > 5000  ? '#600b25' :
           value > 3000  ? '#8e0d33' :
           value > 1000  ? '#d56567' :
           value > 500   ? '#f23f63':
           value > 200   ? '#a16d19' :
           value > 100   ? '#d18045' :
           value > 50    ? '#c9cb1a' :
                           '#f7f265';
}

// Load Map
function loadMap(year) {
    fetch(`/data/${year}`)
    .then(res => res.json())
    .then(data => {

        if (geojsonLayer) map.removeLayer(geojsonLayer);

        fetch("https://raw.githubusercontent.com/johan/world.geo.json/master/countries.geo.json")
        .then(res => res.json())
        .then(geoData => {

            geojsonLayer = L.geoJson(geoData, {

                style: function(feature) {
                    let value = data[feature.id] || 0;

                    return {
                        fillColor: getColor(value),
                        weight: 1,
                        color: 'white',
                        fillOpacity: 0.7
                    };
                },

                onEachFeature: function(feature, layer) {

                    let value = data[feature.id] || 0;

                    // CLICK EVENT 🔥
                    layer.on('click', function() {
                        layer.bindPopup(
                            `<b>${feature.properties.name}</b><br>
                             CO₂ Emission: ${value.toFixed(2)}`
                        ).openPopup();
                    });

                    // Hover effect
                    layer.on('mouseover', function() {
                        this.setStyle({weight: 2, color: '#00FFD5'});
                    });

                    layer.on('mouseout', function() {
                        geojsonLayer.resetStyle(this);
                    });
                }

            }).addTo(map);

        });

    });
}

// Top 10 Chart
function loadTop10(year) {
    fetch(`/top10/${year}`)
    .then(res => res.json())
    .then(data => {

        if (barChart) barChart.destroy();

        barChart = new Chart(document.getElementById("barChart"), {
            type: 'bar',
            data: {
                labels: data.countries,
                datasets: [{
                    label: 'Top 10 CO₂ Emitters',
                    data: data.values
                }]
            }
        });

    });
}

// Trend Chart
function loadTrend() {
    let country = document.getElementById("countryInput").value;

    fetch(`/trend/${country}`)
    .then(res => res.json())
    .then(data => {

        if (lineChart) lineChart.destroy();

        lineChart = new Chart(document.getElementById("lineChart"), {
            type: 'line',
            data: {
                labels: data.years,
                datasets: [{
                    label: country + " CO₂ Trend",
                    data: data.values,
                    fill: false
                }]
            }
        });

    });
}

// Slider
let slider = document.getElementById("yearSlider");
let yearValue = document.getElementById("yearValue");

slider.oninput = function() {
    yearValue.innerHTML = this.value;
    loadMap(this.value);
    loadTop10(this.value);
};

// Initial Load
loadMap(2000);
loadTop10(2000);