const API_BASE = "";

const els = {
  q: document.getElementById("q"),
  results: document.getElementById("results"),
  loading: document.getElementById("loading"),
  error: document.getElementById("error"),
  resultCount: document.getElementById("resultCount"),
  btnReset: document.getElementById("btnReset"),
  apiStatus: document.getElementById("apiStatus"),
  year: document.getElementById("year"),
};

els.year.textContent = new Date().getFullYear();

let map, markersLayer;
let debounceTimer = null;

function escapeHtml(s){
  return String(s ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function setLoading(on){ els.loading.classList.toggle("hidden", !on); }
function setError(msg){
  els.error.textContent = msg || "";
  els.error.classList.toggle("hidden", !msg);
}
function setCount(n){ els.resultCount.textContent = `${n} résultat${n > 1 ? "s" : ""}`; }

function initMap(){
  map = L.map("map").setView([20, -12], 5);

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: "&copy; OpenStreetMap contributors",
  }).addTo(map);

  markersLayer = L.layerGroup().addTo(map);
}

function clearMarkers(){ markersLayer.clearLayers(); }

function getLat(city){ return city.latitude ?? city.lat ?? null; }
function getLng(city){ return city.longitude ?? city.lng ?? null; }

function addCityMarker(city){
  const lat = getLat(city);
  const lng = getLng(city);
  if (lat === null || lng === null) return;

  const title = `${city.name_fr ?? "Ville"}${city.name_ar ? ` (${city.name_ar})` : ""}`;
  const region = city.region ?? "";

  const marker = L.marker([lat, lng]).addTo(markersLayer);
  marker.bindPopup(`<b>${escapeHtml(title)}</b><br>${escapeHtml(region)}`);
}

function focusCity(city){
  const lat = getLat(city);
  const lng = getLng(city);
  if (lat === null || lng === null) return;
  map.setView([lat, lng], 9, { animate: true });
}

async function apiGet(path){
  const url = `${API_BASE}${path}`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return await res.json();
}

async function checkApi(){
  try{
    await apiGet("/cities");
    els.apiStatus.textContent = "API: OK";
  }catch{
    els.apiStatus.textContent = "API: OFF";
  }
}

function renderList(cities){
  els.results.innerHTML = "";

  if (!cities.length){
    els.results.innerHTML = `
      <li class="cardItem">
        <div class="cardBody">
          <h3 class="title">Aucun résultat</h3>
          <p class="small">Essaie une autre ville.</p>
        </div>
      </li>
    `;
    return;
  }

  for (const city of cities){
    const nameFr = city.name_fr ?? "Ville";
    const nameAr = city.name_ar ? `(${city.name_ar})` : "";
    const region = city.region ?? "—";
    const pop = city.population ?? "—";
    const desc = city.description_fr ?? "";
    const photo = city.photo_url || "";

    const li = document.createElement("li");
    li.className = "cardItem";

    li.innerHTML = `
      ${photo
        ? `<img class="thumb" src="${escapeHtml(photo)}" alt="${escapeHtml(nameFr)}" loading="lazy">`
        : `<div class="thumb" aria-hidden="true"></div>`}

      <div class="cardBody">
        <div class="cardTop">
          <h3 class="title">${escapeHtml(nameFr)} <span class="small">${escapeHtml(nameAr)}</span></h3>
          <span class="small">${escapeHtml(region)}</span>
        </div>

        <p class="small">Population : ${escapeHtml(pop)}</p>
        ${desc ? `<p class="desc">${escapeHtml(desc)}</p>` : ""}

        <div class="actions">
          <button class="smallBtn" type="button" data-focus>Voir sur la carte</button>
          ${city.photo_url ? `<a class="smallBtn secondary" href="${escapeHtml(city.photo_url)}" target="_blank" rel="noreferrer">Voir la photo</a>` : ""}
        </div>
      </div>
    `;

    li.querySelector("[data-focus]").addEventListener("click", () => focusCity(city));
    els.results.appendChild(li);
  }
}

async function loadAll(){
  setError("");
  setLoading(true);
  try{
    const cities = await apiGet("/cities");
    setCount(cities.length);
    renderList(cities);
    clearMarkers();
    cities.forEach(addCityMarker);
  }catch(e){
    console.error(e);
    setError("Impossible de charger les villes. Vérifie que l’API tourne.");
  }finally{
    setLoading(false);
  }
}

async function search(q){
  const query = (q || "").trim();
  if (!query){
    await loadAll();
    return;
  }

  setError("");
  setLoading(true);

  
  try{
    const cities = await apiGet(`/cities/search?q=${encodeURIComponent(query)}`);
    setCount(cities.length);
    renderList(cities);
    clearMarkers();
    cities.forEach(addCityMarker);
    return;
  }catch{
    
  }

  try{
    const all = await apiGet("/cities");
    const qlow = query.toLowerCase();
    const filtered = all.filter(c =>
      String(c.name_fr || "").toLowerCase().includes(qlow) ||
      String(c.name_ar || "").toLowerCase().includes(qlow) ||
      String(c.region || "").toLowerCase().includes(qlow)
    );
    setCount(filtered.length);
    renderList(filtered);
    clearMarkers();
    filtered.forEach(addCityMarker);
  }catch(e){
    console.error(e);
    setError("Erreur de recherche.");
  }finally{
    setLoading(false);
  }
}

function wire(){
  els.q.addEventListener("input", (e) => {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => search(e.target.value), 250);
  });

  els.btnReset.addEventListener("click", async () => {
    els.q.value = "";
    await loadAll();
    els.q.focus();
  });
}

document.addEventListener("DOMContentLoaded", async () => {
  initMap();
  wire();
  await checkApi();
  await loadAll();
});
