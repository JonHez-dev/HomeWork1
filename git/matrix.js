
function matrix(num){
  let n="";
  
  for(let i=0;i<=num;i++){
    for(let j=0;j<=num;j++){
      
      n=n+`[${i},${j}]`
    }
    n=n+"\n";
  }
  console.log(n);
}

matrix(3);