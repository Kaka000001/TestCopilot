import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Table, Button, Space, Modal, Form, Input, InputNumber, message, Popconfirm, Breadcrumb } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, ArrowLeftOutlined } from '@ant-design/icons';
import { getEnvironments, createEnvironment, updateEnvironment, deleteEnvironment } from '../services/project';

export default function EnvironmentList() {
  const { projectId } = useParams();
  const navigate = useNavigate();
  const [data, setData] = useState([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [loading, setLoading] = useState(false);
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState(null);
  const [form] = Form.useForm();

  const fetchData = async (p = page) => {
    setLoading(true);
    try {
      const res = await getEnvironments(projectId, { page: p, page_size: 10 });
      setData(res.data.items);
      setTotal(res.data.total);
    } catch (e) {} finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchData(1); }, [projectId]);

  const handleAdd = () => {
    setEditing(null);
    form.resetFields();
    form.setFieldsValue({ project_id: Number(projectId) });
    setModalOpen(true);
  };

  const handleEdit = (record) => {
    setEditing(record);
    form.setFieldsValue(record);
    setModalOpen(true);
  };

  const handleDelete = async (id) => {
    await deleteEnvironment(id);
    message.success('删除成功');
    fetchData();
  };

  const handleSubmit = async () => {
    const values = await form.validateFields();
    if (editing) {
      await updateEnvironment(editing.id, values);
      message.success('更新成功');
    } else {
      await createEnvironment(values);
      message.success('创建成功');
    }
    setModalOpen(false);
    fetchData();
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 60 },
    { title: '环境名称', dataIndex: 'name' },
    { title: 'Base URL', dataIndex: 'base_url', ellipsis: true },
    { title: 'UI URL', dataIndex: 'ui_url', ellipsis: true },
    { title: 'DB Host', dataIndex: 'db_host' },
    { title: 'DB Name', dataIndex: 'db_name' },
    {
      title: '操作', width: 160, render: (_, record) => (
        <Space>
          <Button size="small" icon={<EditOutlined />} onClick={() => handleEdit(record)}>编辑</Button>
          <Popconfirm title="确定删除?" onConfirm={() => handleDelete(record.id)}>
            <Button size="small" danger icon={<DeleteOutlined />}>删除</Button>
          </Popconfirm>
        </Space>
      ),
    },
  ];

  return (
    <div>
      <div style={{ marginBottom: 16 }}>
        <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/projects')} style={{ marginRight: 16 }}>返回项目列表</Button>
        <span style={{ fontSize: 18, fontWeight: 'bold' }}>环境管理</span>
      </div>
      <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'flex-end' }}>
        <Button type="primary" icon={<PlusOutlined />} onClick={handleAdd}>新增环境</Button>
      </div>
      <Table rowKey="id" columns={columns} dataSource={data} loading={loading}
        pagination={{ current: page, total, pageSize: 10, onChange: (p) => { setPage(p); fetchData(p); } }} />
      <Modal title={editing ? '编辑环境' : '新增环境'} open={modalOpen} onOk={handleSubmit} onCancel={() => setModalOpen(false)} width={640}>
        <Form form={form} layout="vertical">
          <Form.Item name="project_id" hidden><Input /></Form.Item>
          <Form.Item name="name" label="环境名称" rules={[{ required: true, message: '请输入环境名称' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="base_url" label="Base URL">
            <Input placeholder="http://api.example.com" />
          </Form.Item>
          <Form.Item name="ui_url" label="UI URL">
            <Input placeholder="http://www.example.com" />
          </Form.Item>
          <Form.Item name="db_host" label="数据库主机">
            <Input />
          </Form.Item>
          <Form.Item name="db_port" label="数据库端口" initialValue={3306}>
            <InputNumber style={{ width: '100%' }} />
          </Form.Item>
          <Form.Item name="db_user" label="数据库用户">
            <Input />
          </Form.Item>
          <Form.Item name="db_password" label="数据库密码">
            <Input.Password />
          </Form.Item>
          <Form.Item name="db_name" label="数据库名称">
            <Input />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
