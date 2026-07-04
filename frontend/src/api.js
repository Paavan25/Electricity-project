import axios from "axios";


const api = axios.create({

    baseURL: "http://127.0.0.1:8000/api",

    headers: {
        "Content-Type": "application/json"
    }

});


// Get Vehicle Types
export const getVehicleTypes = () => {

    return api.get("/vehicle-types");

};


// Get Model Info
export const getModelInfo = () => {

    return api.get("/model-info");

};


// Prediction API
export const predict = (data) => {

    console.log("Sending Data:", data);

    return api.post("/predict", data);

};


export default api;