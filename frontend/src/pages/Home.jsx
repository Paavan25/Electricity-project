import { Link } from "react-router-dom";
import { Brain, BatteryCharging, ArrowRight, BarChart3 } from "lucide-react";

export default function Home() {

return (

<div className="max-w-6xl mx-auto">


{/* Hero */}

<div className="text-center py-14">

<div className="inline-flex items-center gap-2 bg-blue-100 text-blue-600 px-5 py-2 rounded-full mb-6">

<Brain size={20}/>

Machine Learning Project

</div>


<h1 className="text-5xl font-bold text-gray-900">

EV Charging Cost Prediction

<br/>

<span className="text-blue-600">

Using Machine Learning

</span>

</h1>


<p className="text-gray-500 text-lg mt-5">

A simple ML system that predicts EV charging cost,
energy required and charging duration.

</p>


<Link to="/predict">

<button className="mt-8 bg-blue-600 text-white px-8 py-3 rounded-xl flex gap-2 mx-auto items-center">

Start Prediction

<ArrowRight/>

</button>

</Link>


</div>





{/* Card */}


<div className="grid grid-cols-1 md:grid-cols-2 gap-8">


<div className="bg-white rounded-2xl shadow p-10 text-center">

<BatteryCharging className="mx-auto text-blue-600" size={90}/>


<h2 className="text-xl font-bold mt-5">

EV Charging Station

</h2>


<p className="text-gray-500">

ML Powered Prediction

</p>


</div>




<div className="bg-white rounded-2xl shadow p-10">


<h2 className="text-2xl font-bold mb-5">

How It Works

</h2>


<p>1. Enter EV charging details</p>

<p>2. Random Forest processes data</p>

<p>3. Predict cost, energy and duration</p>


</div>


</div>





{/* Model */}

<div className="bg-white rounded-2xl shadow p-8 mt-10">


<h2 className="text-xl font-bold flex gap-2">

<BarChart3/>

Model Evaluation

</h2>


<p className="mt-4">

Model Used : 

<b> Random Forest Regressor </b>

</p>


<p>

Accuracy : 

<span className="text-green-600 font-bold">

 97%

</span>

</p>


</div>




<footer className="text-center text-gray-500 mt-10">

Mini Project — Department of EEE

<br/>

React.js • FastAPI • Scikit-learn


</footer>


</div>

)

}