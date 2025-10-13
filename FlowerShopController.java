import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class FlowerShopController {

    @GetMapping("/flowers")
    public String getFlowers() {
        return "Roses are red, Violets are blue, Spring Boot is great, And so are you!";
    }
}