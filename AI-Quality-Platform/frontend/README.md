# AQUA Dashboard

React dashboard for the FastAPI-based AI Quality Platform.

## Local Development

Start the FastAPI backend on port `8000`, then run:

```sh
npm run dev
```

The frontend uses `VITE_API_URL=/api` by default. During Vite development, `/api` is proxied to `http://localhost:8000` and the prefix is stripped before requests reach FastAPI.

## Build

```sh
npm run build
```

For deployments where the API is not mounted behind `/api`, set `VITE_API_URL` to the backend origin before building.
