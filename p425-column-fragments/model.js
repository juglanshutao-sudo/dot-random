const Model=(()=>{function config(columns,height,cards,avoid){if(!Number.isInteger(columns)||columns<2||columns>4||!Number.isInteger(height)||height<60||height>240||!Number.isInteger(cards)||cards<1||cards>16||typeof avoid!=='boolean')throw Error('列2–4；高度60–240整数；组数1–16');return {columns,height,cards,avoid}}
return {config}})();if(typeof module!=='undefined')module.exports=Model;
