import api from "../services/api";

function ResumeUpload() {

  const uploadResume = async (e) => {
    const file = e.target.files[0];
    const formData = new FormData();
    formData.append("file", file);

    const res = await api.post("/upload-resume/", formData);
    alert("Skills: " + res.data.skills.join(", "));
  };

  return (
    <div>
      <h3>Upload Resume</h3>
      <input type="file" onChange={uploadResume} />
    </div>
  );
}

export default ResumeUpload;
