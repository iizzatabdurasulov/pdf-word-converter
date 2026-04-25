import { useState } from 'react';
import axios from 'axios';
import { FileText, ArrowRight, Loader2 } from 'lucide-react';

export const PdfToWord = () => {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);

  const handleConvert = async () => {
    if (!file) return;
    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post('http://localhost:8000/convert/pdf-to-word', formData, {
        responseType: 'blob',
      });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', file.name.replace('.pdf', '.docx'));
      link.click();
    } catch (err) { alert("Xatolik yuz berdi"); }
    finally { setLoading(false); }
  };

  return (
    <div className="p-6 border rounded-xl bg-white shadow-sm">
      <div className="flex items-center space-x-3 mb-4">
        <FileText className="text-red-500" />
        <h3 className="font-bold text-lg">PDF ➔ Word</h3>
      </div>
      <input type="file" accept=".pdf" onChange={(e) => setFile(e.target.files?.[0] || null)} className="mb-4 w-full text-sm" />
      <button onClick={handleConvert} disabled={!file || loading} className="w-full bg-red-500 text-white py-2 rounded-lg flex justify-center items-center gap-2">
        {loading ? <Loader2 className="animate-spin" size={18} /> : <ArrowRight size={18} />}
        Convert
      </button>
    </div>
  );
};


export default PdfToWord;