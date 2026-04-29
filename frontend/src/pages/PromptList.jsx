import { useState, useEffect } from 'react';
import { Table, Button, Space, Modal, Form, Input, Select, message, Popconfirm, TreeSelect } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined } from '@ant-design/icons';
import { getPrompts, createPrompt, updatePrompt, deletePrompt } from '../services/prompt';
import { getCategories } from '../services/category';

export default function PromptList() {
  const [data, setData] = useState([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [loading, setLoading] = useState(false);
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState(null);
  const [form] = Form.useForm();
  const [keyword, setKeyword] = useState('');
  const [categoryFilter, setCategoryFilter] = useState(null);
  const [categoryTree, setCategoryTree] = useState([]);

  const fetchCategories = async () => {
    try {
      const res = await getCategories();
      setCategoryTree(res.data);
    } catch (e) {}
  };

  const fetchData = async (p = page) => {
    setLoading(true);
    try {
      const params = { page: p, page_size: 10, keyword };
      if (categoryFilter !== null) params.category_id = categoryFilter;
      const res = await getPrompts(params);
      setData(res.data.items);
      setTotal(res.data.total);
    } catch (e) {} finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchCategories(); fetchData(1); }, []);

  const handleAdd = () => {
    setEditing(null);
    form.resetFields();
    setModalOpen(true);
  };

  const handleEdit = (record) => {
    setEditing(record);
    form.setFieldsValue(record);
    setModalOpen(true);
  };

  const handleDelete = async (id) => {
    await deletePrompt(id);
    message.success('删除成功');
    fetchData();
  };

  const handleSubmit = async () => {
    const values = await form.validateFields();
    if (editing) {
      await updatePrompt(editing.id, values);
      message.success('更新成功');
    } else {
      await createPrompt(values);
      message.success('创建成功');
    }
    setModalOpen(false);
    fetchData();
  };

  const handleSearch = () => {
    fetchData(1);
  };

  const convertToTreeData = (nodes) => {
    return nodes.map((node) => ({
      value: node.id,
      title: node.name,
      children: node.children ? convertToTreeData(node.children) : [],
    }));
  };

  const columns = [
    { title: 'ID', dataIndex: 'id', width: 80 },
    { title: '标题', dataIndex: 'title', ellipsis: true },
    { title: '内容', dataIndex: 'content', ellipsis: true },
    { title: '使用场景', dataIndex: 'scenario', ellipsis: true },
    { title: '创建时间', dataIndex: 'created_at', width: 180 },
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
      <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'space-between' }}>
        <Space>
          <Input.Search placeholder="搜索提示词" allowClear onSearch={(v) => { setKeyword(v); fetchData(1); }} style={{ width: 200 }} />
          <TreeSelect
            placeholder="按分类筛选"
            allowClear
            treeData={convertToTreeData(categoryTree)}
            style={{ width: 200 }}
            onChange={(v) => { setCategoryFilter(v); }}
          />
          <Button onClick={handleSearch}>筛选</Button>
        </Space>
        <Button type="primary" icon={<PlusOutlined />} onClick={handleAdd}>新增提示词</Button>
      </div>
      <Table rowKey="id" columns={columns} dataSource={data} loading={loading}
        pagination={{ current: page, total, pageSize: 10, onChange: (p) => { setPage(p); fetchData(p); } }} />
      <Modal title={editing ? '编辑提示词' : '新增提示词'} open={modalOpen} onOk={handleSubmit} onCancel={() => setModalOpen(false)} width={700}>
        <Form form={form} layout="vertical">
          <Form.Item name="title" label="标题" rules={[{ required: true, message: '请输入标题' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="content" label="内容" rules={[{ required: true, message: '请输入内容' }]}>
            <Input.TextArea rows={6} />
          </Form.Item>
          <Form.Item name="category_id" label="分类">
            <TreeSelect
              placeholder="选择分类"
              allowClear
              treeData={convertToTreeData(categoryTree)}
            />
          </Form.Item>
          <Form.Item name="scenario" label="使用场景">
            <Input />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
