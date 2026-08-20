ts_table = document.getElementById('table');

var table_data = JSON.parse(document.getElementById('table-data').textContent);

datetime_data = [];
pressure_data = [];

table_data.forEach(function (d) {
    datetime_data.push(d.datetime);
    pressure_data.push(d.pres_kpa)
    
});


var values = [datetime_data, pressure_data];


var table = [{
    type: 'table', 
    header: {
        values: [["<b>Datetime</b>"], ["<b>Pressure (kPa)</b>"]],
        align: "center",
        line: { width: 1, color: "black" },
        fill: { color: '#3d84dab4' },
        font: { family: "Arial", size: 12, color: "white" }
    },
    cells: {
        values: values,
        align: "center",
        line: { color: "black", width: 1 },
        fill: {color: ['#25fefe59', 'white']},
        font: { family: "Arial", size: 11, color: ["black"] }
    }
}];

Plotly.newPlot('ts_table', table)

