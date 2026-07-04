import { useState } from "react";
import { Zap, Send } from "lucide-react";
import { predict } from "../api";


export default function Predict(){


const [form,setForm] = useState({

    vehicle_type:"Car",
    battery_capacity:60,
    current_battery_pct:20,
    target_battery_pct:80,
    charger_power:22,
    electricity_price:8

});


const [result,setResult] = useState(null);



const handlePredict = async()=>{


    // remove old result
    setResult(null);


    if(
        Number(form.target_battery_pct) <=
        Number(form.current_battery_pct)
    ){

        alert(
            "Target battery must be greater than current battery"
        );

        return;

    }



    const inputData = {

        vehicle_type: form.vehicle_type,

        battery_capacity:
        Number(form.battery_capacity),

        current_battery_pct:
        Number(form.current_battery_pct),

        target_battery_pct:
        Number(form.target_battery_pct),

        charger_power:
        Number(form.charger_power),

        electricity_price:
        Number(form.electricity_price)

    };



    console.log(
        "Sending To ML:",
        inputData
    );



    try{


        const res =
        await predict(inputData);



        console.log(
            "ML New Output:",
            res.data
        );


        setResult(
            res.data
        );


    }

    catch(error){


        console.log(
            "Backend Error:",
            error.response?.data
        );


        alert(
            error.response?.data?.detail ||
            "Prediction Failed"
        );

    }


};





return(

<div className="max-w-6xl mx-auto">


<h1 className="text-4xl font-bold text-center mb-10">

Charging Prediction

</h1>



<div className="grid grid-cols-1 md:grid-cols-2 gap-10">



{/* INPUT CARD */}

<div className="bg-white shadow-lg rounded-2xl p-8">


<h2 className="text-xl font-bold mb-5 flex gap-2">

<Zap className="text-blue-600"/>

Input Parameters

</h2>



<label>Vehicle Type</label>


<select

className="input"

value={form.vehicle_type}

onChange={e=>

setForm({

...form,

vehicle_type:e.target.value

})

}

>

<option>Car</option>

<option>Bus</option>

<option>Bike</option>


</select>





<label>Battery Capacity (kWh)</label>


<input

type="number"

className="input"

value={form.battery_capacity}

onChange={e=>

setForm({

...form,

battery_capacity:e.target.value

})

}

/>





<label>Current Battery %</label>


<input

type="range"

min="0"

max="100"

value={form.current_battery_pct}


onChange={e=>

setForm({

...form,

current_battery_pct:e.target.value

})

}

/>


<p>{form.current_battery_pct}%</p>





<label>Target Battery %</label>


<input

type="range"

min="0"

max="100"

value={form.target_battery_pct}


onChange={e=>

setForm({

...form,

target_battery_pct:e.target.value

})

}

/>


<p>{form.target_battery_pct}%</p>






<label>Charger Power</label>


<select

className="input"

value={form.charger_power}


onChange={e=>

setForm({

...form,

charger_power:e.target.value

})

}

>


<option value="3.3">

3.3 kW

</option>


<option value="7.2">

7.2 kW

</option>


<option value="11">

11 kW

</option>


<option value="22">

22 kW

</option>


<option value="50">

50 kW

</option>


</select>







<label>Electricity Price ₹/kWh</label>


<input

type="number"

className="input"

value={form.electricity_price}


onChange={e=>

setForm({

...form,

electricity_price:e.target.value

})

}

/>





<button

onClick={handlePredict}

className="
bg-blue-600
text-white
w-full
py-3
rounded-xl
mt-5
flex
justify-center
gap-2
"

>

<Send/>

Predict


</button>



</div>









{/* RESULT CARD */}


<div className="bg-white shadow-lg rounded-2xl p-8">


<h2 className="text-xl font-bold">

Prediction Result

</h2>



{

result ?

<div className="mt-5 space-y-4">


<h1 className="text-green-600 text-4xl font-bold">


₹ {result.charging_cost}


</h1>



<p>

⚡ Energy :
{result.energy_required} kWh

</p>



<p>

⏱ Duration :
{result.charging_duration} Hours

</p>



<p>

🤖 Model :
{result.model_name}

</p>



<p className="text-gray-600 leading-7">

{result.explanation}

</p>


</div>


:


<p className="text-gray-400 mt-5">

Ready to Predict

</p>


}



</div>



</div>


</div>


)

}