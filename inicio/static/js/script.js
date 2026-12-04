const filas = Array.from(document.querySelectorAll("#rows tr[data-nombre]"));
const buscar = document.getElementById("search");
const filtro = document.getElementById("filter");
function filtrar(){
  const q = buscar.value.trim().toLocaleLowerCase("es");
  const f = filtro.value;
  let visibles = 0;
  filas.forEach(fila => {
    const coincide = fila.dataset.nombre.includes(q) && (f === "Todos" || fila.dataset.estatus === f);
    fila.style.display = coincide ? "" : "none";
    if(coincide) visibles++;
  });
  document.getElementById("empty").style.display = visibles ? "none" : "block";
  document.getElementById("showing").textContent = `Mostrando ${visibles} de ${filas.length} registros`;
}
buscar.addEventListener("input", filtrar);
filtro.addEventListener("change", filtrar);
