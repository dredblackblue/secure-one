import React from "react";

export default function Dashboard() {
  const role = localStorage.getItem("role");

  return (
    <div style={{
      backgroundColor: "#000",
      color: "#0f0",
      height: "100vh",
      display: "flex",
      justifyContent: "center",
      alignItems: "center",
      fontFamily: "Courier New, monospace",
      fontSize: "2rem"
    }}>
      Welcome {role}! You're logged in.
    </div>
  );
}
