/*
var idade;
var nome = "Leticia";

console.log(typeof nome);

idade = 15;
nome = "Larissa";


let mensagem = "Ola " + nome + ".";
let mensagem2 = `Olá ${nome}. Sua idade é ${idade}`;

if(idade >= 18){
    console.log("Seja bem vindo");
}
else{
    console.log("Acesso bloqueado");
}

console.log(mensagem);
console.log(mensagem2)


let primeiroNome;
let idade = 30;

let maioridade = idade >=18;

if(maioridade){
    console.log("Seja bem vindo");
}
else{
    console.log("Acesso bloqueado");
}


let pessoa = {nome:"Leticia",
              idade: 30};

console.log(pessoa);
console.log(pessoa["nome"]);
console.log(pessoa.nome);

let listaDesejos = ["Carro",5,"Apartamento","Videogame",pessoa];

console.log(listaDesejos);
console.log(listaDesejos[0]);

*/

let paragrafo = document.querySelector("#para1");

paragrafo.addEventListener("click",trocaTexto);
paragrafo.addEventListener("mouseover",trocaCor);


function trocaTexto(){
    paragrafo.innerHTML="ttt";
}
function trocaCor(){
    paragrafo.style.background="green";
}