from pathlib import Path

base = Path('Ride_Guard_Online_Gearshop_Frontend')

# Dashboard insertions
path = base / 'src/pages/Dashboard.jsx'
text = path.read_text(encoding='utf-8')
needle = '</div>\n\n        <article className="dashboard-hero-preview">'
idx = text.find(needle, text.find('dashboard-shapes'))
if idx == -1:
    raise SystemExit('Dashboard topbar needle not found')
insert = '''
        <div className="dashboard-topbar">
          <div className="topbar-tabs">
            <button className="tab">Daily</button>
            <button className="tab active">Monthly</button>
            <button className="tab">Yearly</button>
          </div>
          <div className="topbar-right">
            <span className="topbar-label">April 2021</span>
          </div>
        </div>

        '''
text = text[:idx] + insert + text[idx:]

needle2 = '</article>\n\n        <div className="metrics-row">'
idx2 = text.find(needle2)
if idx2 == -1:
    raise SystemExit('Dashboard metrics needle not found')
insert2 = '''
        <div className="dashboard-main-grid">
          <article className="analytics-card revenue-card">
            <div className="analytics-card-header">
              <h2>Revenue</h2>
              <span className="analytics-badge">This week</span>
            </div>
            <div className="chart-placeholder">
              <div className="chart-line">
                <span className="chart-point point-a"></span>
                <span className="chart-point point-b"></span>
                <span className="chart-point point-c"></span>
                <span className="chart-point point-d"></span>
                <span className="chart-point point-e"></span>
              </div>
              <div className="chart-legend">
                <span className="legend-dot blue"></span>
                <span>Online</span>
                <span className="legend-dot neutral"></span>
                <span>Offline</span>
              </div>
            </div>
            <div className="chart-stats">
              <div>
                <p>Total Sale</p>
                <strong>₹{totalSales.toLocaleString()}</strong>
              </div>
              <div>
                <p>Orders</p>
                <strong>{orders.length}</strong>
              </div>
            </div>
          </article>

          <article className="analytics-card small-card">
            <span className="small-card-value">65%</span>
            <p>New Customers</p>
          </article>

          <article className="analytics-card small-card">
            <span className="small-card-value">4.8</span>
            <p>Response Rate</p>
          </article>
        </div>

        '''
text = text[:idx2] + insert2 + text[idx2+len(needle2):]
path.write_text(text, encoding='utf-8')

# OrderHistory insertions
path = base / 'src/pages/OrderHistory.jsx'
text = path.read_text(encoding='utf-8')
text = text.replace("import { useEffect, useState } from 'react';", "import { useEffect, useState } from 'react';\nimport { useNavigate } from 'react-router-dom';")
text = text.replace("  const [orders, setOrders] = useState([]);\n\n  const formatDeliveryDate = (date) =>", "  const [orders, setOrders] = useState([]);\n  const navigate = useNavigate();\n\n  const formatDeliveryDate = (date) =>")
needle3 = '<div className="order-history-header">\n          <h1>Order History</h1>\n          <p>Review your recent orders, delivery details, and product quantities.</p>\n        </div>\n'
idx3 = text.find(needle3)
if idx3 == -1:
    raise SystemExit('OrderHistory header block not found')
text = text[:idx3] + '<div className="order-summary-topbar">\n          <button className="back-button" onClick={() => navigate(-1)}>←</button>\n          <h1>Order Summary</h1>\n        </div>\n        ' + text[idx3:]
needle4 = '<div className="order-summary">\n                <div>\n                  <strong>Order ID:</strong> {order.id}\n                </div>\n                <div>\n                  <strong>Order Date:</strong> {new Date(order.orderDate).toLocaleDateString()}\n                </div>\n                <div>\n                  <strong>Delivery Date:</strong> {new Date(order.deliveryDate).toLocaleDateString()}\n                </div>\n                <div>\n                  <strong>Payment:</strong> {order.paymentMethod.toUpperCase()}\n                </div>\n              </div>\n\n              <div className="order-items">\n'
idx4 = text.find(needle4)
if idx4 == -1:
    raise SystemExit('OrderSummary payment block not found')
insert4 = '''<div className="order-summary">\n                <div>\n                  <strong>Order ID:</strong> {order.id}\n                </div>\n                <div>\n                  <strong>Order Date:</strong> {new Date(order.orderDate).toLocaleDateString()}\n                </div>\n                <div>\n                  <strong>Delivery Date:</strong> {new Date(order.deliveryDate).toLocaleDateString()}\n                </div>\n                <div>\n                  <strong>Payment:</strong> {order.paymentMethod.toUpperCase()}\n                </div>\n              </div>\n\n              <div className="order-delivery-row">\n                <div className="delivery-details">\n                  <span className="delivery-label">Deliver to</span>\n                  <h3>{order.customerName or order.userEmail or 'Customer'}</h3>\n                  <p>{order.address or order.shippingAddress or 'Address not set'}</p>\n                </div>\n                <button className="change-button">Change</button>\n              </div>\n\n              <div className="delivery-note">\n                Help us reach you faster. Please set exact location on map.\n              </div>\n\n              <div className="order-items">\n'''
text = text[:idx4] + insert4 + text[idx4+len(needle4):]
path.write_text(text, encoding='utf-8')
print('PATCHES_DONE')
