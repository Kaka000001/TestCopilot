import { createBrowserRouter, Navigate } from 'react-router-dom';
import MainLayout from '../components/MainLayout';
import Login from '../pages/Login';
import ProjectList from '../pages/ProjectList';
import EnvironmentList from '../pages/EnvironmentList';
import UserList from '../pages/UserList';
import PromptList from '../pages/PromptList';
import CategoryList from '../pages/CategoryList';
import { isAuthenticated } from '../utils/auth';

function PrivateRoute({ children }) {
  return isAuthenticated() ? children : <Navigate to="/login" replace />;
}

const router = createBrowserRouter([
  { path: '/login', element: <Login /> },
  {
    path: '/',
    element: <PrivateRoute><MainLayout /></PrivateRoute>,
    children: [
      { index: true, element: <Navigate to="/projects" replace /> },
      { path: 'projects', element: <ProjectList /> },
      { path: 'projects/:projectId/environments', element: <EnvironmentList /> },
      { path: 'users', element: <UserList /> },
      { path: 'prompts', element: <PromptList /> },
      { path: 'categories', element: <CategoryList /> },
    ],
  },
]);

export default router;
