ts_chart = document.getElementById('chart');

var ts_data = JSON.parse(document.getElementById('chart-data').textContent);


var x_data = [];
var y_data = [];

ts_data.forEach(function (d) {
    x_data.push(d.datetime);
    y_data.push(d.pres_kpa);
});

Plotly.newPlot( ts_chart, [{
x: x_data,
y: y_data }], {
margin: { t: 0 } } );