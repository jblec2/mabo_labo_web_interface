var map = L.map('map').setView([48, -72], 6);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    referrerPolicy:'origin-when-cross-origin',
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);


var sites = JSON.parse(document.getElementById('sites-data').textContent);
var markerEntries = [];


sites.forEach(function (site) {
    var popup = document.createElement('div');
    popup.className = 'site-popup';

    // Setting up popup's title
    var title = document.createElement('div');
    title.className = 'site-popup-title';

    // Setting up href link to site details inside popup
    if (site.id) {
        var titleLink = document.createElement('a');
        titleLink.href = site.detail_url;
        titleLink.target = '_blank';
        titleLink.rel = 'noopener noreferrer';
        titleLink.textContent = site.site_name;
        title.appendChild(titleLink);
    } else {
        title.textContent = site.site_name
    }
    popup.appendChild(title)

    // Setting up popup's content
    var table = document.createElement('table');
    var rows = [
        ['Site name', site.site_name],
        ['Short name', site.site_short_name],
        ['Status', site.status],
        ['Well name', site.well_name]
    ];
    rows.forEach(function (row) {
        var label = row[0], value = row[1];
        if (value === null || value === undefined || value === '') {
            return;
        }
        var tr = document.createElement('tr');
        var th = document.createElement('th');
        th.textContent = label;
        var td = document.createElement('td');
        td.textContent = value;
        tr.appendChild(th);
        tr.appendChild(td);
        table.appendChild(tr);
    });
    popup.appendChild(table);

    var marker = L.marker([site.latitude, site.longitude]).bindPopup(popup);
    markerEntries.push({ marker: marker, site: site });
});


// Adds elements to markers layer and adds them to map
var markerLayer = L.layerGroup(markerEntries.map(function (entry) { return entry.marker; })).addTo(map);


function siteMatchesFilters(site) {
    // Formats text input to filters to match actual values in db
    var name = document.getElementById('filter-site_name').value.trim().toLowerCase();
    if (name && site.site_name.toLowerCase().indexOf(name) === -1) {
        return false;
    }
    var wellnameValue = document.getElementById('filter-well_name').value;
    if (wellnameValue && site.well_name.indexOf(wellnameValue) === -1) {
        return false;
    }

    // Controls behavior of checkboxes
    var wantDeployed = document.getElementById('filter-deployed').checked;
    var wantRemoved = document.getElementById('filter-removed').checked;
    var wantUnknown = document.getElementById('filter-unknown').checked;
    if (wantDeployed && !(site.status === 'deployed')) {
        return false;
    }
    if (wantRemoved && !(site.status === 'removed')) {
        return false;
    }
    if (wantUnknown && !(site.status === 'unknown')) {
        return false;
    }
    return true;
}


function applyFilters() {
    var visibleCount = 0;
    markerEntries.forEach(function (entry) {
        var matches = siteMatchesFilters(entry.site);
        var onMap = markerLayer.hasLayer(entry.marker);
        if (matches) {
            visibleCount += 1;
            if (!onMap) {
                markerLayer.addLayer(entry.marker);
            }
        } else if (onMap) {
            markerLayer.removeLayer(entry.marker);
        }
    });
    document.getElementById('filter-count').textContent = visibleCount + ' / ' + markerEntries.length + ' wells shown';
}


['filter-site_name', 'filter-well_name'].forEach(function (id) {
    document.getElementById(id).addEventListener('input', applyFilters);
});
['filter-deployed', 'filter-removed', 'filter-unknown'].forEach(function (id) {
    document.getElementById(id).addEventListener('change', applyFilters);
});
document.getElementById('filter-reset').addEventListener('click', function () {
    document.getElementById('filter-site_name').value = '';
    document.getElementById('filter-well_name').value = '';
    document.getElementById('filter-deployed').checked = false;
    document.getElementById('filter-removed').checked = false;
    document.getElementById('filter-unknown').checked = false;
    applyFilters();
});


applyFilters();