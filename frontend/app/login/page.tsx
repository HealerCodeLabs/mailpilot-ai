export default function Login() {
  return (
    <div className="flex items-center justify-center h-screen bg-gray-100">
      <a
        href="http://localhost:8000/auth/login/google"
        className="bg-blue-500 text-white px-6 py-3 rounded hover:bg-blue-600"
      >
        Login with Google
      </a>
    </div>
  );
}