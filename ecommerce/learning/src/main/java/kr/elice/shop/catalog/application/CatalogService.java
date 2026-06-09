package kr.elice.shop.catalog.application;

import java.util.List;
import java.util.stream.Collectors;
import kr.elice.shop.catalog.domain.Product;
import kr.elice.shop.catalog.domain.ProductRepository;
import kr.elice.shop.catalog.domain.ProductStatus;
import kr.elice.shop.shared.DomainException;
import kr.elice.shop.shared.ErrorCode;
import kr.elice.shop.shared.Money;
import kr.elice.shop.shared.Page;
import org.springframework.stereotype.Service;

/** 상품 컨텍스트 애플리케이션 서비스입니다. 흐름 조율과 저장소 연결을 담당합니다. */
@Service
public class CatalogService {

    private final ProductRepository products;

    public CatalogService(ProductRepository products) {
        this.products = products;
    }

    /** 멱등 생성: 동일 idempotencyKey 로 이미 등록된 상품이 있으면 그것을 반환합니다. */
    public Product create(String name, long priceWon, int initialStock, String idempotencyKey) {
        if (idempotencyKey != null) {
            List<Product> existing = products.findAll().stream()
                    .filter(p -> idempotencyKey.equals(p.id()))
                    .collect(Collectors.toList());
            if (!existing.isEmpty()) {
                return existing.get(0);
            }
        }
        String id = idempotencyKey != null ? idempotencyKey : products.nextId();
        Product p = Product.create(id, name, Money.won(priceWon), initialStock);
        return products.save(p);
    }

    public Product get(String id) {
        return products.findById(id)
                .orElseThrow(() -> new DomainException(ErrorCode.NOT_FOUND, "상품을 찾을 수 없습니다: " + id));
    }

    public Page<Product> search(String keyword, ProductStatus status, int page, int size) {
        List<Product> all = products.findAll().stream()
                .filter(p -> status == null || p.status() == status)
                .filter(p -> keyword == null || keyword.isBlank()
                        || p.name().contains(keyword))
                .collect(Collectors.toList());
        return Page.of(all, page, size);
    }

    public Product addStock(String id, int qty) {
        Product p = get(id);
        p.addStock(qty);
        return products.save(p);
    }

    public Product reduceStock(String id, int qty) {
        Product p = get(id);
        p.reduceStock(qty);
        return products.save(p);
    }

    public Product archive(String id) {
        Product p = get(id);
        p.archive();
        return products.save(p);
    }
}
