package kr.elice.shop.ordering.web;

import java.util.List;
import java.util.Map;
import kr.elice.shop.ordering.application.OrderService;
import kr.elice.shop.ordering.domain.Order;
import kr.elice.shop.ordering.domain.OrderStatus;
import kr.elice.shop.shared.Page;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

/**
 * 주문 REST API 입니다. 목록·단건·이행을 제공합니다.
 * 취소는 보상 트랜잭션이 필요해 CheckoutController 가 담당합니다.
 */
@RestController
@RequestMapping("/api/orders")
public class OrderController {

    private final OrderService orders;

    public OrderController(OrderService orders) {
        this.orders = orders;
    }

    @GetMapping
    public Map<String, Object> search(
            @RequestParam(required = false) OrderStatus status,
            @RequestParam(defaultValue = "1") int page,
            @RequestParam(defaultValue = "10") int size) {
        Page<Order> result = orders.search(status, page, size);
        List<OrderResponse> items = result.items().stream().map(OrderResponse::from).toList();
        return Map.of("items", items, "total", result.total(),
                "page", result.page(), "size", result.size(), "pages", result.pages());
    }

    @GetMapping("/{id}")
    public OrderResponse get(@PathVariable String id) {
        return OrderResponse.from(orders.get(id));
    }

    @PostMapping("/{id}/fulfill")
    public OrderResponse fulfill(@PathVariable String id) {
        return OrderResponse.from(orders.fulfill(id));
    }
}
