import { Link } from "react-router-dom";

const Home = () => {
  return (
    <div className="container">
      <h2>Bu website hujjatlarni konvertatsiya qiladi</h2>
      <button>
        <Link to={"/wordToPdf"}>word formatidan pdf formatiga o'tish</Link>
      </button>
      <button>
        <Link to={"/pdfToWord"}>pdf formatidan word formatiga o'tish</Link>
      </button>
    </div>
  );
};

export default Home;
