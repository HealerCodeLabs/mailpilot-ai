import axios from "axios";
import type { NextApiRequest, NextApiResponse } from "next";

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  const { endpoint } = req.query;
  const backendUrl = `http://localhost:8000/${endpoint}`;
  const response = await axios({ method: req.method, url: backendUrl, data: req.body });
  res.status(response.status).json(response.data);
}