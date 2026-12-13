const campo1 = document.querySelector("#campo1");
const campo2 = document.querySelector("#campo2");
const seletor = document.querySelector("#operacao");
const botao = document.querySelector("igual");
let resposta = document.querySelector("#resposta");

botao.addEventListener("click", calcular);

function calcular(){
    const valor1 = campo1.value;
    const valor2 = campo2.value;
    resposta.innerHTML = valor1 + valor2;
}