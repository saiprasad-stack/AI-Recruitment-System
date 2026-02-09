import React from "react";
import JobPost from "./jobpost";
import ResumeUpload from "./ResumeUpload";

function Dashboard() {
  return (
    <div>
      <h2>Dashboard</h2>
      <JobPost />
      <ResumeUpload />
    </div>
  );
}

export default Dashboard;
