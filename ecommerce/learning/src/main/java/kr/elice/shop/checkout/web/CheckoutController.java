package kr.elice.shop.checkout.web;

import kr.elice.shop.checkout.application.CheckoutService;
import kr.elice.shop.ordering.domain.Order;
import kr.elice.shop.ordering.web.OrderResponse;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RestController;

/**
 * 체크아웃 REST API 입니다.
 *
 * <p>체크아웃(장바구니→주문)과 주문 취소(예약 해제 + 환불 보상)를 제공합니다.
 * 취소는 사용자 관점에서 주문 자원이므로 /api/orders/{id}/cancel 로 노출하되,
 * 구현은 checkout 오케스트레이션에 둬 ordering 이 checkout 을 역참조하지 않습니다.</p>
 */
@RestController
public class CheckoutController {

    private final CheckoutService checkout;

    public CheckoutController(CheckoutService checkout) {
        this.checkout = checkout;
    }

    public record CheckoutRequest(String cartId) {}

    @PostMapping("/api/checkout")
    public ResponseEntity<OrderResponse> checkout(
            @RequestBody CheckoutRequest req,
            @RequestHeader(value = "Idempotency-Key", required = false) String idemKey) {
        Order order = checkout.checkout(req.cartId(), idemKey);
        return ResponseEntity.status(HttpStatus.CREATED).body(OrderResponse.from(order));
    }

    @PostMapping("/api/orders/{id}/cancel")
    public OrderResponse cancel(@PathVariable String id) {
        return OrderResponse.from(checkout.cancel(id));
    }
}
