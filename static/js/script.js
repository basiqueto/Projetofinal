document.getElementById("menu-bar").addEventListener("click", menuOnClick);


function menuOnClick() {

  console.log("Clicou")

  document.getElementById("menu-bar").classList.toggle("change");
  document.getElementById("nav").classList.toggle("change");
  document.getElementById("menu-bg").classList.toggle("change-bg");

}
