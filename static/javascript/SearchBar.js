
/**
* Ftiaxnei ena  div me epipleon sinartiseis.
* Exei kai .hide()  kai .show()  kai .is_hidden() kai .is_visible(). 
* Kanei kai .remove_fade_out=(opacity_percantge_100=5,interval_milliseconds=30) //Gia na diagrafei to omorfa. 
*
* @param {string} id string - To id tou div (initial id=null). If ==null den kanei tipota.
* @param {string} klasi string - To class tou div (initial klasi=null). If ==null den kanei tipota.
* @param {string} text string - To innerText tou div (initial text=null). If ==null den kanei tipota.
* @returns {HTMLDivElement} Returns the custom div.
*/
function Div(id=null,klasi=null,text=null){
   let custom_element=document.createElement("div")
   
   if(id!=null){
    custom_element.setAttribute("id",id)
   }
   if(klasi!=null){
    custom_element.setAttribute("class",klasi)
   }
   if(text){
    custom_element.innerText=text
   }

   custom_element.append_to_body = (opacity_percantge_100=null,interval_milliseconds=null) => {
    if(!opacity_percantge_100 || !interval_milliseconds){
       document.body.appendChild(custom_element)
    }
    else{
        custom_element.style.display="none"
        document.body.appendChild(custom_element)
        custom_element.show(opacity_percantge_100,interval_milliseconds)
    }
    return custom_element
   };
   

 
   

   custom_element.hide=(opacity_percantge_100=5,interval_milliseconds=30)=>{
    if(custom_element.style.display!=="none"){
        let style_bg=getComputedStyle(custom_element).backgroundColor
        let opacity=parseFloat(style_bg.split(",")[3])
        if(!opacity){
            opacity=1
        }
        
        const interval = setInterval(() => {
            opacity -= opacity_percantge_100/100
            
            if (opacity <= 0) {
                clearInterval(interval)
                custom_element.style.display="none"
            } else {
                if(opacity<0){
                    opacity=0
                }
                custom_element.style.opacity = opacity
            }
        }, interval_milliseconds)
        
    }
   }
   custom_element.show=(opacity_percantge_100=5,interval_milliseconds=90,display_style="block")=>{
    if(custom_element.style.display==="none"){
        
        let opacity=0
        custom_element.style.opacity = opacity
        custom_element.style.display=display_style
        
        const interval = setInterval(() => {

            opacity += opacity_percantge_100/100
            
            if (opacity >= 1) {
                custom_element.style.opacity = 1
                clearInterval(interval)
                
            } else {
                if(opacity>1){
                    opacity=1
                }
                custom_element.style.opacity = opacity
            }
        }, interval_milliseconds)
        
    }
   }

   custom_element.is_hidden=()=>{
    return custom_element.style.display==="none"
   }
   custom_element.is_visible=()=>{
    return !custom_element.is_hidden()
   }
  
   custom_element.clear_inner_html=()=>{
    custom_element.innerHTML=""
   }

   custom_element.remove_fade_out=(opacity_percantge_100=5,interval_milliseconds=45)=>{
    let style_bg=getComputedStyle(custom_element).backgroundColor
    let opacity=parseFloat(style_bg.split(",")[3])
    if(!opacity){
        opacity=1
    }
    
    const interval = setInterval(() => {
        opacity -= opacity_percantge_100/100
        
        if (opacity <= 0) {
            clearInterval(interval)
            custom_element.remove()
        } else {
            custom_element.style.opacity = opacity
        }
    }, interval_milliseconds)
   }

   

   return custom_element
}




/**
     * Ftiaxnei ena button me keimeno X . 
     * Kanei kai .hide() //to eksafanizei
     * Kanei kai .show() //to emfanizei
     * @param {function(): void |null } function_to_handle_click - func pou mpainei sto x_button.onclick  Initial null.
     * @param {string|null} id - string - to id tou button. An null den bazei id. Initial null.
     * @param {string|null} klasi - string - H klasi tou button. An null den bazei klasi. Initial x_button.
*/
function XButton(function_to_handle_click=null,id=null){
    let x_button=Div(id,"x_button")
    x_button.innerText="X"
    if(function_to_handle_click){
        x_button.onclick=()=>{
            function_to_handle_click()
        }
    }
    

    return x_button
}

/**
     * Ftiaxnei ena InputText(input gia text). 
     * Kanei kai .clear_input() //adeiazei to input
     * Kanei kai .get_input() //Epistrefei to keimeno tou input
     * Kanei kai .set_input(input_value) //bazei sto input to input_value
     * 
     * @param {string|null} placeholder - string - ti tha exei os placeholder to input. Initial null.
     * @param {string|null} id - string - To id tou input_text. Initial null.
     * @param {{function(input_value:string): void } } func_on_enter - func pou dexetai os attribute to value tou input kai kanei kati me auto. Ekteleitai kathe fora pou patietai enter mesa sto input.

*/
function InputText(placeholder=null,id=null){
    let input_text=Div(id,"input_text")
    let input=document.createElement("input")
    input.setAttribute("type","text")
    if(placeholder){
        input.setAttribute("placeholder",placeholder)
    }
    
    



    /**
     * Katharizei to text tou input (input.value="")
    */
    input_text.clear_input=()=>{
        input.value=""
    }

    /**
     * Epistrefei to keimeno pou graftike sto input
    */
    input_text.get_input=()=>{
        return input.value
    }

    /**
     * Antikathista to keimeno tou input.
    */
    input_text.set_input=(input_value)=>{
        input.value=input_value
    }

  

    

    input_text.appendChild(input)
    return input_text
}

/**
     * Ftiaxnei ena SearchBar. kathe fora pou pliktologitai ena gramma kanei execute to func_on_key_press to opoio
     * dexetai os attribute tou to keimeno tou input . 
     * Kanei kai .clear_input() kai einai san na patithike to X button(thetei input.value="")
     * Kanei kai .set_input("video") //thetei input.value="video"
     * Kanei kai .set_input_and_execute_func("video") //thetei input.value="video" kai trexei kai tin func_on_key_press("video")
     * Kanei kai .get_input() //epistrefei os string to input.value 
     * Kanei kai .set_waiting_time_in_ms(new_ms) //thetei posi ora tha kanei na trexei to func_on_key_press .
     * 
     * @param {string} placeholder - string - ti tha exei os placeholder to input
     * @param {{function(input_value:string,self:SearchBar): void } } func_on_key_press - func pou dexetai os attribute to value tou input kai to idio to searchbar kai kanei kati me auta. Ekteleitai kathe fora pou patietai gramma h otan patithei to koumpi X(ekteleitai automata me value_input="").
     * @param {integer } waiting_time_in_ms - xronos pou perimenei mipos plikrologithei kai allo gramma oste na min kanei execute sinexeia to func_on_key_press
     * @example 
     * const search_bar=SearchBar("Search...",(input_value)=>{alert(input_value)},950) // tha ftiaxei ena search_bar pou oti grafei o user tha to kanei alert,
     * //otan patithei to X button kanei alert empty string. an ena gramma patithei grigorotera apo 950ms meta apo ena allo tha ginoun alert kai ta duo mazi
*/
function SearchBar(placeholder,func_on_key_press,waiting_time_in_ms=950) {
    let search_bar=Div(null,"search_bar")
    
    let input=InputText(placeholder,null)

    let button=XButton(()=>{
        input.clear_input()
        
        func_on_key_press("",search_bar)
    },null)
    

    /**
     * Katharizei to text tou input (input.value="")
    */
    search_bar.clear_input=()=>{
        input.clear_input()
        func_on_key_press(input.get_input(),search_bar)
    }
    search_bar.get_input=()=>{
        return input.get_input()
    }
    search_bar.set_input=(input_value)=>{
        input.set_input(input_value)
       
    }
    search_bar.set_input_and_execute_func=(input_value)=>{
        input.set_input(input_value)
        func_on_key_press(input_value,search_bar)
    }

    search_bar.set_waiting_time_in_ms=(new_ms)=>{
        waiting_time_in_ms=new_ms
    }

    let search_string=""
    input.addEventListener("input",()=>{
        let string_to_search=input.get_input()
        search_string=input.get_input()
        setTimeout(()=>{
            if(string_to_search===search_string){
                func_on_key_press(search_string,search_bar)
            }
            
        },waiting_time_in_ms)
        
        
    })
    
    search_bar.appendChild(input)
    search_bar.appendChild(button)
    return search_bar
}


