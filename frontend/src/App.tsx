import { Route, Routes } from "react-router-dom";
import Home from "./routes/Home";
import PdfToWord from "./routes/PdfToWord";
import WordToPdf from "./routes/WordToPdf";

const App = () => {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/pdfToWord" element={<PdfToWord />} />
      <Route path="/wordToPDf" element={<WordToPdf />} />
    </Routes>
  );
};

export default App;
