import { BrowserRouter, Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";

import Home from "./pages/Home";
import Predict from "./pages/Predict";
import Workflow from "./pages/Workflow";


export default function App() {

  return (

    <BrowserRouter>

      <Navbar />

      <div className="min-h-screen bg-slate-50 px-6 py-6">

        <Routes>

          <Route
            path="/"
            element={<Home />}
          />

          <Route
            path="/predict"
            element={<Predict />}
          />

          <Route
            path="/workflow"
            element={<Workflow />}
          />

        </Routes>

      </div>


    </BrowserRouter>

  );

}