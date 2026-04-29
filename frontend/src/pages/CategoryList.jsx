import { useState, useEffect } from 'react';
import { Button, Space, Modal, Form, Input, InputNumber, message, Popconfirm, Card, Tree } from 'antd';
import { PlusOutlined, EditOutlined, DeleteOutlined, FolderOutlined, FolderOpenOutlined } from '@ant-design/icons';
import { getCategories, createCategory, updateCategory, deleteCategory } from '../services/category';

export default function CategoryList() {
  const [treeData, setTreeData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState(null);
  const [form] = Form.useForm();

  const fetchData = async () => {
    setLoading(true);
    try {
      const res = await getCategories();
      setTreeData(res.data);
    } catch (e) {} finally {
      setLoading(false);
    }
  };

  useEffect(() => { fetchData(); }, []);

  const handleAdd = (parentId = null) => {
    setEditing(null);
    form.resetFields();
    if (parentId) form.setFieldsValue({ parent_id: parentId });
    setModalOpen(true);
  };

  const handleEdit = (node) => {
    setEditing(node);
    form.setFieldsValue({ name: node.name, parent_id: node.parent_id, sort_order: node.sort_order });
    setModalOpen(true);
  };

  const handleDelete = async (id) => {
    await deleteCategory(id);
    message.success('删除成功');
    fetchData();
  };

  const handleSubmit = async () => {
    const values = await form.validateFields();
    if (editing) {
      await updateCategory(editing.id, values);
      message.success('更新成功');
    } else {
      await createCategory(values);
      message.success('创建成功');
    }
    setModalOpen(false);
    fetchData();
  };

  const convertToAntTreeData = (nodes) => {
    return nodes.map((node) => ({
      key: node.id,
      title: (
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', width: '100%', minWidth: 300 }}>
          <span>{node.name}</span>
          <Space size="small" style={{ marginLeft: 16 }}>
            <Button type="link" size="small" icon={<PlusOutlined />} onClick={(e) => { e.stopPropagation(); handleAdd(node.id); }} />
            <Button type="link" size="small" icon={<EditOutlined />} onClick={(e) => { e.stopPropagation(); handleEdit(node); }} />
            <Popconfirm title="确定删除?" onConfirm={() => handleDelete(node.id)}>
              <Button type="link" size="small" danger icon={<DeleteOutlined />} onClick={(e) => e.stopPropagation()} />
            </Popconfirm>
          </Space>
        </div>
      ),
      icon: node.children && node.children.length > 0 ? <FolderOpenOutlined /> : <FolderOutlined />,
      children: node.children ? convertToAntTreeData(node.children) : [],
    }));
  };

  return (
    <div>
      <div style={{ marginBottom: 16, display: 'flex', justifyContent: 'flex-end' }}>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => handleAdd()}>新增分类</Button>
      </div>
      <Card loading={loading}>
        {treeData.length > 0 ? (
          <Tree
            showIcon
            defaultExpandAll
            treeData={convertToAntTreeData(treeData)}
          />
        ) : (
          <div style={{ textAlign: 'center', color: '#999', padding: 40 }}>暂无分类数据</div>
        )}
      </Card>
      <Modal title={editing ? '编辑分类' : '新增分类'} open={modalOpen} onOk={handleSubmit} onCancel={() => setModalOpen(false)}>
        <Form form={form} layout="vertical">
          <Form.Item name="name" label="分类名称" rules={[{ required: true, message: '请输入分类名称' }]}>
            <Input />
          </Form.Item>
          <Form.Item name="parent_id" label="上级分类ID（留空为顶级分类）">
            <InputNumber style={{ width: '100%' }} min={1} placeholder="输入上级分类ID" />
          </Form.Item>
          <Form.Item name="sort_order" label="排序" initialValue={0}>
            <InputNumber style={{ width: '100%' }} min={0} />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
}
