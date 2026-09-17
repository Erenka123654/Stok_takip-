-- Demo verisi yalnızca yerel geliştirme için. Kullanıcıları demo-seed.mjs oluşturur.
INSERT INTO tenants(id,name,slug) VALUES('demo-tenant','Örnek Teknik Servis','ornek-teknik-servis');
INSERT INTO branches(id,tenant_id,name) VALUES('demo-branch-1','demo-tenant','Merkez'),('demo-branch-2','demo-tenant','Kadıköy');
INSERT INTO subscriptions(id,tenant_id,plan_id,status,starts_at) VALUES('demo-subscription','demo-tenant','professional','active',CURRENT_TIMESTAMP);
INSERT INTO tenant_settings(tenant_id,phone,email,currency) VALUES('demo-tenant','0212 555 00 00','info@example.invalid','TRY');
INSERT INTO service_statuses(id,tenant_id,name,color,position,terminal) VALUES
('demo-status-1','demo-tenant','Cihaz kabul edildi','amber',0,0),
('demo-status-2','demo-tenant','Ön inceleme bekliyor','amber',1,0),
('demo-status-3','demo-tenant','Arıza tespiti yapılıyor','amber',2,0),
('demo-status-4','demo-tenant','Müşteri onayı bekleniyor','amber',3,0),
('demo-status-5','demo-tenant','Onarım sırasında','blue',4,0),
('demo-status-6','demo-tenant','Parça bekleniyor','amber',5,0),
('demo-status-7','demo-tenant','Test aşamasında','blue',6,0),
('demo-status-8','demo-tenant','Onarım tamamlandı','green',7,1),
('demo-status-9','demo-tenant','Onarılamadı','red',8,1),
('demo-status-10','demo-tenant','Müşteri tarafından reddedildi','red',9,1),
('demo-status-11','demo-tenant','Teslime hazır','green',10,0),
('demo-status-12','demo-tenant','Teslim edildi','green',11,1),
('demo-status-13','demo-tenant','İptal edildi','red',12,1);
INSERT INTO customers(id,tenant_id,branch_id,name,phone,email) VALUES
('demo-customer-1','demo-tenant','demo-branch-1','Ayşe Yılmaz','0532 555 12 34','ayse@example.invalid'),
('demo-customer-2','demo-tenant','demo-branch-2','Mehmet Demir','0544 555 56 78','mehmet@example.invalid');
INSERT INTO devices(id,tenant_id,branch_id,customer_id,type,brand,model,imei) VALUES
('demo-device-1','demo-tenant','demo-branch-1','demo-customer-1','Telefon','Apple','iPhone 13','111222333444555');
INSERT INTO devices(id,tenant_id,branch_id,customer_id,type,brand,model,serial_number) VALUES
('demo-device-2','demo-tenant','demo-branch-2','demo-customer-2','Bilgisayar','Lenovo','ThinkPad T14','SN-DEMO-002'),
('demo-device-3','demo-tenant','demo-branch-1','demo-customer-1','Yazıcı','HP','LaserJet Pro','SN-DEMO-003');
INSERT INTO service_orders(id,tenant_id,branch_id,service_number,tracking_code,customer_id,device_id,status_id,issue,total_cents) VALUES
('demo-order-1','demo-tenant','demo-branch-1','SRV-DEMO-001','DEMO-TRACK-001','demo-customer-1','demo-device-1','demo-status-5','Ekran açılmıyor',350000),
('demo-order-2','demo-tenant','demo-branch-2','SRV-DEMO-002','DEMO-TRACK-002','demo-customer-2','demo-device-2','demo-status-11','Batarya hızlı bitiyor',180000),
('demo-order-3','demo-tenant','demo-branch-1','SRV-DEMO-003','DEMO-TRACK-003','demo-customer-1','demo-device-3','demo-status-3','Kağıt sıkışması',0);
INSERT INTO inventory_items(id,tenant_id,branch_id,sku,name,quantity,critical_level,sale_cents) VALUES
('demo-part-1','demo-tenant','demo-branch-1','SCREEN-13','iPhone 13 ekranı',8,3,280000),
('demo-part-2','demo-tenant','demo-branch-2','BAT-T14','ThinkPad T14 batarya',2,3,120000);
INSERT INTO payments(id,tenant_id,branch_id,order_id,amount_cents,method,actor_id) VALUES('demo-payment-1','demo-tenant','demo-branch-1','demo-order-1',100000,'cash','demo-owner');
