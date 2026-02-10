{
  "targets": [
    {
      "target_name": "tree_sitter_ferret_manifest_binding",
      "dependencies": ["<!(node -p \"require('tree-sitter-cli').bindings)\")"],
      "sources": [
        "src/parser.c",
        "src/scanner.c",
      ],
      "include_dirs": [
        "<!(node -p \"require('tree-sitter-cli').include)\")",
      ],
    }
  ]
}
