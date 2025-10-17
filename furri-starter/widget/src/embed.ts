
import React from "react";
import { createRoot } from "react-dom/client";
import ChatWidget from "./ChatWidget";
import "./index.css";

(function(){
  const script = document.currentScript as HTMLScriptElement;
  const apiBase = script?.getAttribute("data-api") || "";
  const mountId = script?.getAttribute("data-mount-id") || "furri-widget";
  let mount = document.getElementById(mountId);
  if (!mount) {
    mount = document.createElement("div");
    mount.id = mountId;
    document.body.appendChild(mount);
  }
  createRoot(mount).render(React.createElement(ChatWidget, { apiBase }));
})();
