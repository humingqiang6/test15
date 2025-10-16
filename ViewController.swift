import UIKit

class MyViewController: UIViewController {
    
    // MARK: - Lifecycle
    
    override func viewDidLoad() {
        super.viewDidLoad()
        setupView()
    }
    
    // MARK: - Setup
    
    private func setupView() {
        view.backgroundColor = .systemBackground
        title = "My View Controller"
        
        // Add any additional setup here
    }
    
    // MARK: - Actions
    
    // Add any actions here
    
    // MARK: - Private Methods
    
    // Add any private methods here
}