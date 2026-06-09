# 03_build · 이커머스 쇼핑 current-state

> build 단계가 끝난 현재 구현 상태를 기록합니다. 각 컨텍스트는 domain·application·
> infrastructure·web 네 레이어로 분리되어 있습니다.

## 모듈 구조 (모놀리식 · DDD)

```
src/main/java/kr/elice/shop
├── ShopApplication.java
├── shared/                       Money · ErrorCode · DomainException · Page · ApiExceptionHandler
├── catalog/
│   ├── domain/                   Product · ProductStatus · ProductRepository(port)
│   ├── application/              CatalogService
│   ├── infrastructure/           InMemoryProductRepository
│   └── web/                      ProductController · ProductResponse
├── inventory/
│   ├── domain/                   Reservation · ReservationStatus · ReservationRepository(port)
│   ├── application/              InventoryService (synchronized reserve, oversell 방지)
│   ├── infrastructure/           InMemoryReservationRepository
│   └── web/                      InventoryController
├── cart/
│   ├── domain/                   Cart · CartRepository(port)
│   ├── application/              CartService
│   ├── infrastructure/           InMemoryCartRepository
│   └── web/                      CartController · CartView
├── ordering/
│   ├── domain/                   Order · OrderLine · OrderStatus · OrderRepository(port)
│   ├── application/              OrderService
│   ├── infrastructure/           InMemoryOrderRepository
│   └── web/                      OrderController · OrderResponse
├── payment/
│   ├── domain/                   Payment · PaymentStatus · PaymentGateway(port) · PaymentRepository(port)
│   ├── application/              PaymentService (멱등 결제·예약확정·환불)
│   ├── infrastructure/           InMemoryPaymentRepository · DemoPaymentGateway
│   └── web/                      PaymentController · PaymentResponse
└── checkout/
    ├── application/              CheckoutService (체크아웃 + 취소 보상)
    └── web/                      CheckoutController
```

## API 표면 (21개)

| 메서드 | 경로 | 설명 |
| --- | --- | --- |
| POST | /api/products | 상품 등록 (Idempotency-Key) |
| GET | /api/products | 검색·상태필터·페이징 목록 |
| GET | /api/products/{id} | 상품 단건 |
| POST | /api/products/{id}/stock-additions | 재고 추가 |
| POST | /api/products/{id}/stock-reductions | 재고 차감 |
| POST | /api/products/{id}/archive | 아카이브 |
| GET | /api/inventory/{productId} | 가용 재고 조회 |
| POST | /api/carts | 장바구니 생성 |
| GET | /api/carts/{id} | 장바구니 조회 (총액 계산) |
| POST | /api/carts/{id}/items | 상품 담기 |
| PATCH | /api/carts/{id}/items/{productId} | 수량 변경 |
| DELETE | /api/carts/{id}/items/{productId} | 항목 삭제 |
| POST | /api/carts/{id}/clear | 비우기 |
| POST | /api/checkout | 체크아웃 (Idempotency-Key) |
| GET | /api/orders | 주문 목록 (상태필터·페이징) |
| GET | /api/orders/{id} | 주문 단건 |
| POST | /api/orders/{id}/fulfill | 이행 |
| POST | /api/orders/{id}/cancel | 취소 (예약 해제 + 환불 보상) |
| POST | /api/payments | 결제 (Idempotency-Key) |
| GET | /api/payments/{id} | 결제 단건 |
| POST | /api/payments/{id}/refund | 환불 |

## 설계 메모

- 모든 비즈니스 규칙은 애그리거트(Product·Reservation·Cart·Order·Payment) 안에 모여 있습니다. 서비스는 흐름을 조율하고 저장소와 연결합니다.
- 저장소는 포트 인터페이스로 추상화되어 인메모리 어댑터로 동작합니다. 운영에서는 JPA 어댑터로 교체합니다.
- 컨텍스트 간 결합은 단방향입니다. inventory·cart → catalog, payment → ordering·inventory, checkout → 전부. 순환 의존 없음.
- 가격은 주문 시점에 OrderLine 으로 스냅샷되어 이후 상품 가격 변동과 무관합니다.
- InventoryService.reserve() 는 productId.intern() 락으로 동시 예약 oversell 을 막습니다.
- 취소 엔드포인트(/api/orders/{id}/cancel)는 URL은 ordering 자원이지만 보상 로직은 CheckoutController 가 담당해 ordering → checkout 역참조를 방지합니다.
- 멱등 키가 적용되는 엔드포인트: 상품 등록·체크아웃·결제 (3곳).

## 테스트 결과

```
./gradlew build   → BUILD SUCCESSFUL
```

| 테스트 클래스 | 케이스 수 | 결과 |
| --- | --- | --- |
| ProductTest | 4 | ✅ PASS |
| OrderTest | 5 | ✅ PASS |
| InventoryServiceTest | 5 | ✅ PASS |
| ShopE2ETest | 9 | ✅ PASS |
| **합계** | **23** | **✅ 전부 green** |
