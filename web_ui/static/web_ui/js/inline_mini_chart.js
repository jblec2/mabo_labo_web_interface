ts_chart = document.getElementById('inline_mini_chart');

var ts_data = JSON.parse(document.getElementById('inline_mini_chart-data').textContent);

var x_data = [];
var y_data = [];

ts_data.forEach(function (d) {
    x_data.push(d.datetime);
    y_data.push(d.pres_kpa);
});

var options = {
  series: [
    {
      name: 'Datetime',
      data: y_data,
    },
  ],
  chart: {
    type: 'area',
    height: 150,
    zoom: {
      enabled: false,
    },
  },
  dataLabels: {
    enabled: false,
  },
  stroke: {
    curve: 'straight',
  },
  labels: x_data,
  xaxis: {
    type: 'datetime',
  },
  yaxis: {
    title: {
        text :'Pressure (kPa)'}
  },
  legend: {
    horizontalAlign: 'left',
  },
  stroke: {width: 1}
}

var chart = new ApexCharts(document.querySelector('#inline_mini_chart'), options)
chart.render()