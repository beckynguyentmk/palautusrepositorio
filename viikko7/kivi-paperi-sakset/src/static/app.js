const nimet = {
  k: "Kivi",
  p: "Paperi",
  s: "Sakset",
};

const pelimuotoNimet = {
  a: "Ihminen vastaan ihminen",
  b: "Ihminen vastaan yksinkertainen tekoäly",
  c: "Ihminen vastaan parannettu tekoäly",
};

let pelitunnus = null;
let pelityyppi = null;

function naytaTila(tila) {
  document.querySelector("#piste1").textContent = tila.pisteet.pelaaja1;
  document.querySelector("#piste2").textContent = tila.pisteet.pelaaja2;
  document.querySelector("#tasapelit").textContent = tila.pisteet.tasapelit;

  if (tila.viimeisin) {
    document.querySelector("#viimeisin").textContent =
      `Edellinen kierros: ${nimet[tila.viimeisin.pelaaja1]} — ` +
      `${nimet[tila.viimeisin.pelaaja2]}`;
  }

  if (tila.peli_paattynyt) {
    const voittaja =
      tila.pisteet.pelaaja1>tila.pisteet.pelaaja2 ? "Pelaaja 1" : "Pelaaja 2";
    document.querySelector("#tila").textContent =
      `${voittaja} voitti ottelun!`;
  } else if (tila.pelityyppi === "a" && tila.odottaa_toka_siirtoa) {
    document.querySelector("#tila").textContent =
      "Ensimmäisen pelaajan siirto tallennettu. Pelaaja 2, tee siirtosi.";
  } else {
    document.querySelector("#tila").textContent =
      "Valitse kivi, paperi tai sakset.";
  }

  document.querySelectorAll("[data-siirto]").forEach((button) => {
    button.disabled = tila.peli_paattynyt;
  });
}

async function aloitaPeli(valittuPelityyppi) {
  const edellinenPelitunnus = pelitunnus;
  const vastaus = await fetch("/api/peli", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      pelityyppi: valittuPelityyppi,
      pelitunnus: edellinenPelitunnus,
    }),
  });

  const tila = await vastaus.json();
  if (!vastaus.ok) {
    document.querySelector("#tila").textContent = tila.virhe;
    return;
  }

  pelitunnus = tila.pelitunnus;
  pelityyppi = tila.pelityyppi;
  document.querySelector("#valikko").hidden = true;
  document.querySelector("#peli").hidden = false;
  document.querySelector("#pelimuoto").textContent = pelimuotoNimet[pelityyppi];
  naytaTila(tila);
}

document.querySelectorAll("[data-pelityyppi]").forEach((button) => {
  button.addEventListener("click", () => aloitaPeli(button.dataset.pelityyppi));
});

document.querySelectorAll("[data-siirto]").forEach((button) => {
  button.addEventListener("click", async () => {
    const vastaus = await fetch("/api/kierros", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        pelitunnus,
        siirto: button.dataset.siirto,
      }),
    });

    const tila = await vastaus.json();
    if (!vastaus.ok) {
      document.querySelector("#tila").textContent = tila.virhe;
      return;
    }
    naytaTila(tila);
  });
});

document.querySelector("#uusi-peli").addEventListener("click", () => {
  document.querySelector("#valikko").hidden = false;
  document.querySelector("#peli").hidden = true;
  document.querySelector("#viimeisin").textContent = "";
});
